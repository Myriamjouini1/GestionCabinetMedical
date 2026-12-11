from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
from django.shortcuts import get_object_or_404
from django.views.generic import ListView, CreateView
from .forms import doctorForm


# Create your views here.
def home(request,classe):
    return HttpResponse(f"<h1>Bienvenue sur la page d'accueil de GestionCabinetMedical - {classe}</h1>")
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})
def doctorDetail(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    context = {
        'doctor': doctor,
        'rdvs': doctor.appointments.select_related('patient')  # Assuming you have a related name for the RDV model
    }
    return render(request, 'Account/doctor_details.html', context)
class DoctorListView(ListView):
    model = Doctor
    template_name = 'Account/doctor_list.html'
    context_object_name = 'doctors'
class DoctorCreateView(CreateView):

    model = Doctor
    template_name = 'Account/form.html'
    form_class = doctorForm
