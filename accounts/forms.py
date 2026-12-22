from django import forms
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


# This file contains the forms for the accounts app.
# It includes the forms for password reset, set new password, login, and register.
# It also includes the forms for password reset email and set new password.
# It also includes the forms for login and register.
# It also includes the forms for password reset email and set new password.


# This form is used to reset the password by email.
class PasswordResetEmailForm(PasswordResetForm):
    # This method is used to initialize the form.
    def __init__(self, *args, **kwargs):
        # This is used to initialize the form.
        super().__init__(*args, **kwargs)
        # This is used to update the email widget: add class and placeholder.
        self.fields['email'].widget.attrs.update(
            {
                'class': 'form-control input-text',
                'placeholder': 'Email Address',
            }
        )

# This form is used to set a new password.
class SetNewPasswordForm(SetPasswordForm):
    # This method is used to initialize the form.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # This loop is used to update the widgets of the form: add class and placeholder.
        for field in self.fields.values():
            field.widget.attrs.update(
                {
                    'class': 'form-control input-text',
                    'placeholder': 'New password',
                }
            )
        # This is used to update the confirm new password widget: add class and placeholder.
        self.fields['new_password2'].widget.attrs['placeholder'] = 'Confirm new password'

# This form is used to login.
class LoginForm(AuthenticationForm):
    # This method is used to initialize the form.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # This is used to update the username widget: add class and placeholder.
        self.fields['username'].widget.attrs.update(
            {
                'class': 'form-control input-text',
                'placeholder': 'Username',
            }
        )
        # This is used to update the password widget: add class and placeholder.
        self.fields['password'].widget.attrs.update(
            {
                'class': 'form-control input-text',
                'placeholder': 'Password',
            }
        )
    # This method is used to clean the username.
    def clean_username(self):
        username = self.cleaned_data.get('username')
        # This is used to check if the username is empty.
        if not username:
            return username
        existing = User.objects.filter(username__iexact=username).first()
        # This is used to check if the username is already taken.
        if existing:
            # Log in with SAM1234, sam1234, etc. — use stored username for auth
            return existing.username
        return username

# This form is used to register a new user.
class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control input-text',
                'placeholder': 'First Name',
            }
        ),
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control input-text',
                'placeholder': 'Last Name',
            }
        ),
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control input-text',
                'placeholder': 'Email Address',
            }
        ),
    )
    # This method is used to initialize the form.
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2',
        )

    # This method is used to initialize the form.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {
            'username': 'Username',
            'password1': 'Password',
            'password2': 'Confirm Password',
        }
        # This loop is used to update the widgets of the form.
        for name in ('username', 'password1', 'password2'):
            self.fields[name].widget.attrs.update(
                {
                    'class': 'form-control input-text',
                    'placeholder': placeholders[name],
                }
            )

    # This method is used to clean the username: check if the username is already taken.
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if (
            username
            and User.objects.filter(username__iexact=username).exists()
        ):
            raise ValidationError('This username is already taken.')
        return username

    # This method is used to clean the email: check if the email is already registered.
    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError('This email is already registered.')
        return email

    # This method is used to save the user.
    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user