from django.contrib import messages
from django.shortcuts import redirect

from .forms import InquiryForm
from .models import Contact


def inquiry_already_sent(request, car, email=None):
    """True if this user (or guest email) already has an inquiry for this car."""
    qs = Contact.objects.filter(car=car)
    if request.user.is_authenticated:
        return qs.filter(user=request.user).exists()
    if email:
        return qs.filter(email__iexact=email).exists()
    return False


def process_car_inquiry(request, car):
    """
    Validate POST data and save a Contact. Returns a redirect response on success,
    or None when the form is invalid (flash error is set).
    """
    form = InquiryForm(request.POST)
    if not form.is_valid():
        messages.error(
            request,
            'Your message could not be sent. Please check required fields and try again.',
        )
        return None, form

    email = form.cleaned_data['email']
    if inquiry_already_sent(request, car, email=email):
        messages.warning(
            request,
            'You have already sent an inquiry for this vehicle. We will get back to you shortly.',
        )
        return redirect('car_details', pk=car.pk), form

    contact: Contact = form.save(commit=False)
    contact.car = car
    contact.user = request.user if request.user.is_authenticated else None
    contact.save()

    from .emailing import send_inquiry_emails

    admin_sent, customer_sent = send_inquiry_emails(car, contact)

    if admin_sent:
        messages.success(
            request,
            'Your request has been submitted, we will get back to you shortly.',
        )
    elif customer_sent:
        messages.warning(
            request,
            'We emailed you a confirmation, but the dealership notification failed. '
            'Check the runserver terminal and EMAIL_* in .env.',
        )
    else:
        messages.warning(
            request,
            'Your inquiry was saved, but email could not be sent. '
            'Use a Gmail App Password in .env or watch the runserver terminal if using console email.',
        )

    return redirect('car_details', pk=car.pk), form