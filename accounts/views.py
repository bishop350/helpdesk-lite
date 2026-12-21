from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group

from django.contrib import messages

from .forms import RegistrationForm, LoginForm


# USER REGISTRATION
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Automatically assign new users to Customers group
            customers_group, created = Group.objects.get_or_create(
                name='Customers'
            )
            user.groups.add(customers_group)

            login(request, user)

            messages.success(
                request,
                'Your account was created successfully!'
            )

            return redirect('dashboard')

    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


# USER DASHBOARD
@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')


# USER LOGIN WITH EMAIL
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = User.objects.filter(
                email__iexact=email
            ).first()

            if user:
                authenticated_user = authenticate(
                    request,
                    username=user.username,
                    password=password
                )

                if authenticated_user:
                    login(request, authenticated_user)
                    return redirect('dashboard')

            form.add_error(None, 'Invalid email or password.')

    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


# USER LOGOUT
@login_required
def user_logout(request):
    logout(request)
    return redirect('login')