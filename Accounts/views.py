from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from Accounts.forms import RegistrationForm 
from Accounts.models import User


# DJANGO's TWO-STEP FORM PATTERN DEMONSTRATED ---> Render empty page or process the GET/POST request

# register_view() handles both displaying an empty registration page (GET) and processing a submitted sign-up form (POST)
def register_view(request):
    # If and when user clicks 'Submit', the 'POST' method becomes True and the if block runs
    if request.method == 'POST':
        # Below, passes the submitted data to our form
        form = RegistrationForm(request.POST)

        if form.is_valid():
            # Below, form.save() creates the user in the database 
            user = form.save()
            
            # Automatically logs in the newly registered user and starts a session
            login(request, user)

            return redirect('Accounts:dashboard')

    # Creates a blank, empty instance of your form from 'forms.py'
    else: 
        form = RegistrationForm()

    # Renders an empty registration page using the 'register.html'
    return render(
        request,
        'auth/register.html',
        {'form': form}
    )
    

# What is the Accounts:dashboard Syntax?
    # The app_name:url_name format is called URL Namespacing (or reverse URL resolution)
    # It comes from two lines in your Accounts/urls.py 
    
            # app_name = 'Accounts'  # <--- The namespace (before the colon)

            # urlpatterns = [
            #     path('dashboard/', views.dashboard_view, name='dashboard'),  # <--- The URL name (after the colon)
            # ]

    

# LOGIN 
def login_view(request):
    # The if block evaluates to False when someone simply visits /accounts/login/, so execution jumps straight to the else: block
    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )
        # Passes both the request object (needed by Django's authentication backend to check cookies/session state) and the submitted form data (request.POST) into the form
        
        # Unlike ModelForm, AuthenticationForm does not have a .save() method because you aren't creating a new user—you're fetching an existing one)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect('Accounts:dashboard')
            # Redirects the browser to /accounts/dashboard/, where dashboard_view checks request.user.role and routes them to either the Driver or Owner dashboard

    else:
        form = AuthenticationForm()

    return render(
        request,
        'auth/login.html',
        {'form': form}
    )





# DASHBOARD
@login_required
# If user tries to visit 'accounts/dashboard/driver', the @login_required decorator redirects the user to the login page
def dashboard_view(request):

    if request.user.role == User.Role.OWNER:
        return redirect('Accounts:owner_dashboard')

    return redirect('Accounts:driver_dashboard')
    # Default dashboard is the 'driver_dashboard'


@login_required
def driver_dashboard(request):

    if request.user.role != User.Role.DRIVER:
        return redirect('Accounts:dashboard')

    return render(
        request,
        'auth/driver_dashboard.html'
    )


@login_required
def owner_dashboard(request):

    if request.user.role != User.Role.OWNER:
        return redirect('Accounts:dashboard')

    return render(
        request,
        'auth/owner_dashboard.html'
    )
    

# LOGOUT
@login_required
@require_POST
    # Ensures this view only runs if the incoming request is a POST request (submitted via a <form method="post"> containing a {% csrf_token %})
    # If someone tries to type /accounts/logout/ directly into their browser address bar (GET request) or embeds an <img src="/accounts/logout/"> tag on another website to force-logout your users (a CSRF attack), Django rejects it with a 405 Method Not Allowed error.
def logout_view(request):
    logout(request)
    return redirect('Accounts:login')