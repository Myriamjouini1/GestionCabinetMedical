from django.contrib import admin
from .models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment

class Appointmentstacked(admin.StackedInline):
    model = Appointment
    extra = 1

class DoctorAdmin(admin.ModelAdmin):
    inlines = [Appointmentstacked]
    list_display = ('first_name', 'last_name', 'specialties')

    @admin.display(description='Specialties')
    def specialties(self, obj):
        return ', '.join(specialty.name for specialty in obj.specialities.all())

admin.site.register(User)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient)
admin.site.register(Specialty)
