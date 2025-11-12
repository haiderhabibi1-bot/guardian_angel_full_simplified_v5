from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class CustomerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username','first_name','last_name','email','password1','password2')
class LawyerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    specialty = forms.CharField(required=False)
    years_practice = forms.IntegerField(required=False)
    class Meta:
        model = User
        fields = ('username','first_name','last_name','email','password1','password2')
