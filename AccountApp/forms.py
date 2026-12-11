from django import forms
from .models import Doctor

class doctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['license_number', 'username', 'last_name', 'first_name', 'email', 'specialities']
        wingets = {
            'license_number': forms.TextInput(attrs={'class': 'form-control'})}
