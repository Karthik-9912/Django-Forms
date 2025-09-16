from django import forms
from .models import InstagramRegister

class RegisterForm(forms.ModelForm):
    class Meta:
        model=InstagramRegister
        fields='__all__'