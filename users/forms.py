from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Student


class RegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ["username", "full_name", "password1", "password2"]


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "course", "emial", "address", "phone_no"]
        labels = {
            "emial": "Email",
        }
