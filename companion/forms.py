# companion/forms.py

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
    # Add an email field (optional but good practice)
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        # We only ask for username and email here. 
        # Passwords are handled by UserCreationForm automatically.
        fields = ['username', 'email']