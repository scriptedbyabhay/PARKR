from django.urls import path
from . import views

app_name = 'Accounts'

urlpatterns = [

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard_view, name='dashboard'),

    path(
        'dashboard/driver/',
        views.driver_dashboard,
        name='driver_dashboard'
    ),

    path(
        'dashboard/owner/',
        views.owner_dashboard,
        name='owner_dashboard'
    ),

]