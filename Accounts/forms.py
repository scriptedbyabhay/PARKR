from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()
    # Dynamically looks up whatever model is set as AUTH_USER_MODEL in your settings.py ('Accounts.User')
    
    # Using get_user_model() instead of importing User directly is a Django best practice that keeps your forms reusable

# This RegistrationForm builds the sign-up fields from your User model, checks that the two entered passwords match and meet Django's security rules, and safely hashes the password before saving the new user to the database
class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(
        widget = forms.PasswordInput,
        label = "Password"
    )
    
    password2 = forms.CharField(
        widget = forms.PasswordInput, # widget = forms.PasswordInput renders <input type="password"> in HTML so typed characters appear as dots (••••••)
        label = "Confirm Password"
    )
    
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'phone_number',
            'role'
        ]
        
        help_texts = {
            'username': None,
        }
        
        # Puts the requirement inside the Username box (disappears when typing)
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Letters, digits and @/./+/-/_ only'
            }),
        }
       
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