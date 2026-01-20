from django import forms 
from account. models import User,Profile
from django.contrib.auth.forms import UserCreationForm

class UserForm(UserCreationForm):
    class Meta:
        model=User
        fields=["first_name", "last_name", "email", "phone", "username", "password1", "password2"]


class LoginForm(forms.Form):
    email=forms.CharField(max_length=100,widget=forms.TextInput(attrs={"class":"form-control"}))
    password=forms.CharField(max_length=100,widget=forms.PasswordInput(attrs={"class":"form-control"}))

class ProfileForm(forms.ModelForm):
    class Meta:
        model=Profile
        exclude=["owner"]

