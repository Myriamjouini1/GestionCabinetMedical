from django.contrib import admin
from .models import Appointment
@admin.action(description='update selected appointment')
def confirm_appointment(model, request, queryset):
    queryset.update(status='confirmed')

@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ('reason', 'status', 'Appointment_date')
    list_filter = ('status', 'reason')
    list_per_page = 2
    list_editable = ('status', 'Appointment_date')
    search_fields = ('reason', 'status')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('rdv description', {'fields': ('reason', 'status')}),
        ('rdv dates', {'fields': ('Appointment_date', 'duration')}),
    )
