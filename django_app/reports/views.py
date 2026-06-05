import asyncio
import requests
import httpx
from django.http import JsonResponse
from django.core.exceptions import SynchronousOnlyOperation
from .models import Report


def serialize_reports(qs):
    return [r.as_dict() for r in qs]


async def get_all_reports():
    """Async helper to fetch all reports"""
    reports = []
    async for report in Report.objects.all().aiterator():
        reports.append(report)
    return reports


def sync_view(request):
    # Synchronous baseline: DB sync, requests sequential
    reports = Report.objects.all()[:5]
    r1 = requests.get('http://mock_api:8001/api/data_source_one')
    r2 = requests.get('http://mock_api:8001/api/data_source_two')
    return JsonResponse({
        'reports': serialize_reports(reports),
        'source_one_data': r1.json(),
        'source_two_data': r2.json(),
    })


async def naive_async_view(request):
    # async ORM but blocking HTTP calls (mistake)
    reports_all = await get_all_reports()
    reports = reports_all[:5]
    # blocking calls - these will block the event loop
    r1 = requests.get('http://mock_api:8001/api/data_source_one')
    r2 = requests.get('http://mock_api:8001/api/data_source_two')
    return JsonResponse({
        'reports': serialize_reports(reports),
        'source_one_data': r1.json(),
        'source_two_data': r2.json(),
    })


async def true_async_view(request):
    async with httpx.AsyncClient() as client:
        db_task = get_all_reports()
        api1 = client.get('http://mock_api:8001/api/data_source_one')
        api2 = client.get('http://mock_api:8001/api/data_source_two')
        db_results, resp1, resp2 = await asyncio.gather(db_task, api1, api2)

    reports = db_results[:5]
    return JsonResponse({
        'reports': serialize_reports(reports),
        'source_one_data': resp1.json(),
        'source_two_data': resp2.json(),
    })


async def sync_error_view(request):
    # Intentionally call synchronous ORM from async context to trigger SynchronousOnlyOperation
    try:
        count = Report.objects.count()
        return JsonResponse({'count': count})
    except SynchronousOnlyOperation:
        raise


async def resilient_async_view(request):
    async with httpx.AsyncClient() as client:
        db_task = get_all_reports()
        api1 = client.get('http://mock_api:8001/api/data_source_one')
        api2 = client.get('http://mock_api:8001/api/data_source_two?fail=true')
        results = await asyncio.gather(db_task, api1, api2, return_exceptions=True)

    db_results, r1, r2 = results
    reports = db_results[:5] if not isinstance(db_results, Exception) else []
    source_one = r1.json() if not isinstance(r1, Exception) else {'error': str(r1)}
    if isinstance(r2, Exception):
        source_two = {'error': 'Service unavailable'}
    else:
        source_two = r2.json()

    return JsonResponse({
        'reports': serialize_reports(reports),
        'source_one_data': source_one,
        'source_two_data': source_two,
    })
