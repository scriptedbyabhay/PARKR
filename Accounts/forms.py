from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()

class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(
        widget = forms.PasswordInput,
        label = "Password"
    )
    
    password2 = forms.CharField(
        widget = forms.PasswordInput,
        label = "Confirm Password"
    )
    
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'role'
        ]
       
    # PASSWORD CLEANING & VALIDATION 
    def clean(self):
        cleaned_data = super().clean()
        
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        
        if password1 and password2:
            if password1 != password2:
                self.add_error(
                    'password2',
                    'Passwords do not match'
                )
                
            else:
                try:
                    validate_password(password1, self.instance)
                except ValidationError as error:
                    self.add_error('password1', error)
                    
        return cleaned_data
    
    def save(self, commit = True):
        user = super().save(commit = False)
        user.set_password(self.cleaned_data['password1'])
        
        if commit:
            user.save()
            
        return user