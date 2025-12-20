# companion/forms.py

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
    # Add an optional email field
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        # We only ask for username and email here. 
        # Passwords are handled by UserCreationForm automatically.
        fields = ['username', 'email']