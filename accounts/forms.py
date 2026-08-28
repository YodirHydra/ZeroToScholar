from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import StudentProfile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ('country', 'education_level', 'phone_number', 'bio', 'profile_photo')