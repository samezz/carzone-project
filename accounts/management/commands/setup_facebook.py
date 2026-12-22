import os

from allauth.socialaccount.models import SocialApp
from django.contrib.sites.models import Site
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        'Set Sites domain for local dev and create/update the Facebook SocialApp '
        'from FACEBOOK_APP_ID and FACEBOOK_APP_SECRET environment variables.'
    )

    def handle(self, *args, **options):
        site = Site.objects.get_current()
        # Meta App Domains accept localhost, not 127.0.0.1 — use the same host in the browser.
        site.domain = 'localhost:8000'
        site.name = 'Carzone'
        site.save()
        self.stdout.write(self.style.SUCCESS(f'Site updated: {site.domain}'))

        client_id = os.environ.get('FACEBOOK_APP_ID', '').strip()
        secret = os.environ.get('FACEBOOK_APP_SECRET', '').strip()
        if not client_id or not secret:
            self.stdout.write(
                self.style.WARNING(
                    'Skipping SocialApp: set FACEBOOK_APP_ID and '
                    'FACEBOOK_APP_SECRET, then run this command again.'
                )
            )
            return

        if not client_id.isdigit():
            self.stdout.write(
                self.style.ERROR(
                    'FACEBOOK_APP_ID must be numeric digits only (Meta → Basic → App ID). '
                    f'Got: {client_id!r}'
                )
            )
            return

        app, created = SocialApp.objects.update_or_create(
            provider='facebook',
            defaults={
                'name': 'Facebook',
                'client_id': client_id,
                'secret': secret,
            },
        )
        app.sites.set([site.pk])
        verb = 'Created' if created else 'Updated'
        self.stdout.write(self.style.SUCCESS(f'{verb} Facebook SocialApp in admin'))