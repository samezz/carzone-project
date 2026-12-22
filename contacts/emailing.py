import logging

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def _deliver(subject, body, recipient):
    if not recipient:
        return False
    try:
        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [recipient],
            fail_silently=False,
        )
        return True
    except Exception:
        logger.exception('Failed to send email to %s', recipient)
        return False


def send_inquiry_emails(car, contact):
    """
    Notify dealership admin and send a short confirmation to the customer.
    Returns (admin_sent, customer_sent).
    """
    admin_email = (
        get_user_model()
        .objects.filter(is_superuser=True, is_active=True)
        .exclude(email='')
        .values_list('email', flat=True)
        .first()
    )
    if not admin_email:
        logger.error('Inquiry email skipped: no superuser with an email address.')

    admin_sent = _deliver(
        f'New car inquiry: {car.title}',
        (
            f'{car.title} has been inquired about.\n\n'
            f'From: {contact.first_name} {contact.last_name}\n'
            f'Email: {contact.email}\n'
            f'Phone: {contact.phone or "—"}\n'
            f'City/State: {contact.city}, {contact.state}\n'
            f'Need: {contact.customer_need}\n'
            f'Message: {contact.message or "—"}\n\n'
            f'Open Django admin → Contacts for the full record.'
        ),
        admin_email,
    )

    customer_sent = _deliver(
        f'We received your inquiry about {car.title}',
        (
            f'Hi {contact.first_name},\n\n'
            f'Thank you for contacting Carzone about {car.title}. '
            f'We have received your message and will get back to you shortly.\n\n'
            f'— Carzone Team'
        ),
        contact.email,
    )

    return admin_sent, customer_sent