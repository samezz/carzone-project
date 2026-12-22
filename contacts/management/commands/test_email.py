from django.conf import settings
from django.core.mail import send_mail
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Send a test message using EMAIL_* from settings / .env'

    def handle(self, *args, **options):
        to = settings.EMAIL_HOST_USER
        if not to:
            self.stderr.write('Set EMAIL_HOST_USER in .env.')
            return

        if 'console' in settings.EMAIL_BACKEND:
            self.stdout.write(
                self.style.WARNING(
                    'EMAIL_HOST_PASSWORD is empty — using console backend (output below, not your inbox).'
                )
            )
        else:
            self.stdout.write(f'SMTP {settings.EMAIL_HOST}:{settings.EMAIL_PORT} as {to}')
        try:
            send_mail(
                'Carzone test email',
                'If you received this, inquiry emails will work.',
                settings.DEFAULT_FROM_EMAIL,
                [to],
                fail_silently=False,
            )
        except Exception as exc:
            self.stderr.write(self.style.ERROR(f'Failed: {exc}'))
            self.stderr.write(
                'Gmail often rejects a normal account password. Create an App Password '
                'at https://myaccount.google.com/apppasswords and put it in EMAIL_HOST_PASSWORD.'
            )
            return

        self.stdout.write(self.style.SUCCESS(f'Sent to {to}. Check your inbox.'))