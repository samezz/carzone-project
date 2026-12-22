from django.core.management.base import BaseCommand

from pages.models import Service, SiteSettings

DEFAULT_SERVICES = (
    ('Free Support', 'flaticon-support-2', 'Help choosing the right vehicle and financing options.'),
    ('Super Fast', 'flaticon-speed', 'Quick responses on inquiries and test-drive scheduling.'),
    ('Repairing', 'flaticon-motor', 'Trusted service partners for maintenance and repairs.'),
    ('AIR conditioning', 'flaticon-air-conditioner', 'Climate system inspection and service.'),
    ('Oil Change', 'flaticon-fuel', 'Routine oil changes to keep your car running smoothly.'),
    ('Engine Repair', 'flaticon-wheel', 'Diagnostics and engine work from certified technicians.'),
    ('Dealership', 'flaticon-car-2', 'New and pre-owned inventory with transparent pricing.'),
    ('Security', 'flaticon-lock', 'Secure paperwork and verified vehicle history where available.'),
    ('Trusted Agents', 'flaticon-deal', 'Experienced staff to guide you from browse to buy.'),
)


class Command(BaseCommand):
    help = 'Seed default site settings and services (safe to run once)'

    def handle(self, *args, **options):
        SiteSettings.load()
        if Service.objects.exists():
            self.stdout.write('Services already present — skipped.')
            return

        for index, (title, icon, description) in enumerate(DEFAULT_SERVICES, start=1):
            Service.objects.create(
                title=title,
                description=description,
                icon_class=icon,
                sort_order=index,
            )

        self.stdout.write(self.style.SUCCESS(f'Created {len(DEFAULT_SERVICES)} services.'))