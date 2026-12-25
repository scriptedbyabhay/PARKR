from django.db import models
from django.conf import settings

# Create your models here.
class ParkingSpace(models.Model):
    class ParkingType(models.TextChoices):
        TWO_WHEELER = 'TWO_WHEELER', 'Two Wheeler'
        FOUR_WHEELER = 'FOUR_WHEELER', 'Four Wheeler'
    
    # OWNER RELATIONSHIP
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = 'parking_spaces'
        # owner.parking_spaces.all() retrieves all parking listings by a specific owner
    )
    
    # PARKING SPACE DETAILS
    title = models.CharField(max_length=150)
    description = models.TextField()
    
    # LOCATION DETAILS
    address = models.CharField(max_length=255) 
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    
    # PARKING CATEGORY
    parking_type = models.CharField(
        max_length = 20,
        choices = ParkingType.choices
    )
    
    # PRICING
    hourly_rate = models.DecimalField(
        max_digits = 8, 
        decimal_places = 2
    )
    
    # LISTING
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
  