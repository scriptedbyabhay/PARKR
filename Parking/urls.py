from django.urls import path
from Parking import views

app_name = 'parking'

urlpatterns = [
    path('add/', views.add_parking_space, name='add_parking_space'),
    path('my-spaces/', views.my_parking_spaces, name='my_parking_spaces'),
    path('update/<int:pk>/', views.update_parking_space, name='update_parking_space'),
    path('delete/<int:pk>/', views.delete_parking_space, name='delete_parking_space'),
]
