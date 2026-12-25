from django import forms
from Parking.models import ParkingSpace

class ParkingSpaceForm(forms.ModelForm):
    class Meta:
        model = ParkingSpace
        
        # Which fields does Django offer by default??
        fields = [
            'title',
            'description',
            'address',
            'city',
            'pincode',
            'parking_type',
            'hourly_rate'
        ]