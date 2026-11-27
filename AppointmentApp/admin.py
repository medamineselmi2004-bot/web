from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'appointment_date', 'doctor', 'patient', 'status')
    list_filter = ('status',)
    readonly_fields = ('created_at', 'updated_at')