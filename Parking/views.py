from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from Parking.forms import ParkingSpace, ParkingSpaceForm
from Accounts.models import User

# List Parking Space(s)
@login_required
def add_parking_space(request):
    if request.user.role != User.Role.OWNER:
        return redirect('Accounts:dashboard')
    
    if request.method == 'POST':
        form = ParkingSpaceForm(request.POST)
        
        if form.is_valid():
            parking_space = form.save(commit=False)
            # commit=False creates the model object without immediately saving it
            
            parking_space.owner = request.user
            # We assign the currently logged-in Owner to the owner field
            
            parking_space.save()
            # Now, we save the complete object in the database
            
            messages.success(
                request,
                'Parking space added successfully!'
            )
            
            # The 'parking' is not the application name 'Parking'; It is the 'app_name = 'parking' defined in Parking/urls.py'
            return redirect('parking:add_parking_space')
        
    else:
        form = ParkingSpaceForm()
        
    return render(
        request,
        'parking/add_parking_space.html',
        {'form': form}
    )
    
    
# View Parking Spaces(s)
@login_required
def my_parking_spaces(request):
    if request.user.role != User.Role.OWNER:
        return redirect('Accounts:dashboard')
    
    parking_spaces = ParkingSpace.objects.filter(
        owner = request.user
    ).order_by('-created_at')
    
    return render(
        request,
        'parking/my_parking_spaces.html',
        {'parking_spaces': parking_spaces}
    )


# Update Parking Space(s)
@login_required
def update_parking_space(request, pk):
    if request.user.role != User.Role.OWNER:
        return redirect('Accounts:dashboard')
    
    # Create a uniform 404 Error page with a redirect to dashboard
    parking_space = get_object_or_404(
        ParkingSpace,
        pk=pk,
        owner=request.user
    )
    
    if request.method == 'POST':
        form = ParkingSpaceForm(request.POST, instance=parking_space)
        
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Changes saved'
            )
            return redirect('parking:my_parking_spaces')
            
    else:
            form = ParkingSpaceForm(instance=parking_space)
            
    return render(
        request,
        'parking/update_parking_space.html',
        {
            'form': form,
            'parking_space': parking_space
        }
    )
    
    
# Delete Parking Space(s)
@login_required
def delete_parking_space(request, pk):
    if request.user.role != User.Role.OWNER:
        return redirect('Accounts:dashboard')
    
    parking_space = get_object_or_404(
        ParkingSpace,
        pk=pk,
        owner=request.user
    )
    
    if request.method == 'POST':
        parking_space.delete()
        
        messages.success(
            request,
            'Parking space deleted successfully!'
        )
        
        return redirect('parking:my_parking_spaces')
    
    return render(
        request,
        'parking/delete_parking_space.html',
        {'parking_space':parking_space}
    )