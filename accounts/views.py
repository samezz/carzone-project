from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import redirect, render

from contacts.models import Contact

from .forms import LoginForm, RegisterForm


def login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth.login(request, user)
            messages.success(request, 'You are logged in.')
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('dashboard')
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account was created. You can log in now.')
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def logout(request):
    auth.logout(request)
    return render(request, 'accounts/logout.html')


@login_required(login_url='login')
def dashboard(request):
    inquiries = (
        Contact.objects.filter(
            Q(user=request.user)
            | Q(email__iexact=request.user.email, user__isnull=True)
        )
        .select_related('car')
        .order_by('-created_date')
    )
    return render(
        request,
        'accounts/dashboard.html',
        {'inquiries': inquiries},
    )