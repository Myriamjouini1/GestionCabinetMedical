from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor


# Create your views here.
def home(request):
    return HttpResponse("<h1>Bienvenue sur la page d'accueil de GestionCabinetMedical</h1>")
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})
