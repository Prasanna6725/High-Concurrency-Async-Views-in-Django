import requests
import json

base_url = 'http://localhost:8000'
endpoints = ['/health', '/sync/', '/naive-async/', '/true-async/', '/sync-error/', '/resilient-async/']

for endpoint in endpoints:
    try:
        resp = requests.get(f'{base_url}{endpoint}', timeout=5)
        print(f'{endpoint}: Status {resp.status_code}')
        if resp.status_code == 200:
            data = resp.json()
            if 'reports' in data:
                print(f'  - Has {len(data["reports"])} reports')
            if 'source_one_data' in data:
                print(f'  - Has source_one_data: {data["source_one_data"].get("source")}')
            if 'source_two_data' in data:
                print(f'  - Has source_two_data: {data["source_two_data"].get("source")}')
        else:
            print(f'  - Response: {resp.text[:100]}')
    except Exception as e:
        print(f'{endpoint}: ERROR - {str(e)[:80]}')
