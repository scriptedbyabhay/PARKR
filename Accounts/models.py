from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    class Role(models.TextChoices):
        DRIVER = 'DRIVER', 'Driver'
        OWNER = 'OWNER', 'Owner'
     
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