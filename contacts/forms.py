from django import forms

from .models import Contact


class InquiryForm(forms.ModelForm):
    phone = forms.CharField(required=False, max_length=100)

    class Meta:
        model = Contact
        fields = (
            'first_name',
            'last_name',
            'customer_need',
            'city',
            'state',
            'email',
            'phone',
            'message',
        )