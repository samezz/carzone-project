import logging

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from cars.models import Car
from cars.search_helpers import filter_choices

from .forms import ContactForm
from .models import ContactMessage, Service, Team

logger = logging.getLogger(__name__)


def teams_context():
    return {'teams': Team.objects.all()}


def _banner_cars():
    featured = Car.objects.filter(is_featured=True).order_by('-created_date')[:3]
    if featured.exists():
        return featured
    return Car.objects.all().order_by('-created_date')[:3]


def home(request):
    featured_cars = Car.objects.filter(is_featured=True).order_by('-created_date')
    if not featured_cars.exists():
        featured_cars = Car.objects.all().order_by('-created_date')[:6]
    latest_cars = Car.objects.all().order_by('-created_date')[:6]
    context = {
        **teams_context(),
        **filter_choices(),
        'featured_cars': featured_cars,
        'latest_cars': latest_cars,
        'banner_cars': _banner_cars(),
    }
    return render(request, 'pages/home.html', context)


def about(request):
    showcase_cars = Car.objects.all().order_by('-created_date')[:3]
    context = {
        **teams_context(),
        'showcase_cars': showcase_cars,
    }
    return render(request, 'pages/about.html', context)


def services(request):
    service_list = Service.objects.all()
    return render(
        request,
        'pages/services.html',
        {'services': service_list},
    )


def _notify_admin_contact(message: ContactMessage) -> bool:
    admin_email = (
        get_user_model()
        .objects.filter(is_superuser=True, is_active=True)
        .exclude(email='')
        .values_list('email', flat=True)
        .first()
    )
    if not admin_email:
        return False
    try:
        send_mail(
            f'Contact form: {message.subject}',
            (
                f'From: {message.name}\n'
                f'Email: {message.email}\n'
                f'Phone: {message.phone or "—"}\n\n'
                f'{message.message}'
            ),
            settings.DEFAULT_FROM_EMAIL,
            [admin_email],
            fail_silently=False,
        )
        return True
    except Exception:
        logger.exception('Contact form email failed')
        return False


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        message = form.save()
        if _notify_admin_contact(message):
            messages.success(
                request,
                'Thank you — your message was sent. We will reply shortly.',
            )
        else:
            messages.warning(
                request,
                'Your message was saved, but we could not send email right now.',
            )
        return redirect('contact')

    return render(request, 'pages/contact.html', {'form': form})