from django.core.management.base import BaseCommand
from reports.models import Report


class Command(BaseCommand):
    help = 'Seed the database with sample Report records'

    def handle(self, *args, **options):
        if Report.objects.count() >= 10:
            self.stdout.write('Already seeded')
            return
        for i in range(1, 11):
            Report.objects.create(title=f'Report {i}', content=f'Sample content {i}')
        self.stdout.write('Seeded 10 reports')
