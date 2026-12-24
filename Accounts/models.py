from django.db import models
from django.contrib.auth.models import AbstractUser

# This User model creates a custom database table for your users by extending Django's built-in user system with two extra columns: phone_number and role

# In your project's settings.py, setting AUTH_USER_MODEL = 'Accounts.User' tells Django to use this custom table instead of its default auth_user table
class User(AbstractUser):
    class Role(models.TextChoices):
        DRIVER = 'DRIVER', 'Driver'
        OWNER = 'OWNER', 'Owner'
        # Creates a clean, structured list of allowed user roles inside your User class so you can reference them safely in Python code (like User.Role.OWNER in your views.py) instead of typing raw strings that could have typos
        
        # 'DRIVER' / 'OWNER': The exact string saved inside the database column.
        # 'Driver' / 'Owner': The human-readable label displayed automatically in form <select> dropdowns and the Django Admin panel.
     
    # Additional field   
    phone_number = models.CharField(
        max_length = 15,
        blank = True
    )
    
    # Store the user's role — By default, a newly created user is a Driver
    role = models.CharField(
        max_length = 10,
        choices = Role.choices,
        default = Role.DRIVER
    )
    
    def __str__(self):
        return self.username
    # Controls how a User record appears whenever it is printed as text—such as in the Django Admin interface, error logs, or the Python shell—showing their username instead of <User: User object (1)>
    