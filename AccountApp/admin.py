from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.models import Appointment
from .models import Doctor, Patient, Specialty, User


# Rendez-vous affichés à l'intérieur de la fiche Médecin / Patient
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
    readonly_fields = ('created_at', 'updated_at')


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'license_number', 'phone')
    filter_horizontal = ('specialties',)
    inlines = [AppointmentStacked]
    fieldsets = UserAdmin.fieldsets + (
        ("Informations médecin", {'fields': ('license_number', 'phone', 'specialties')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations médecin", {'fields': ('first_name', 'last_name', 'email',
                                             'license_number', 'phone', 'specialties')}),
    )

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj))
        if obj is not None:
            readonly.append('license_number')
        return readonly


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')
    inlines = [AppointmentStacked]
    fieldsets = UserAdmin.fieldsets + (
        ("Informations patient", {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations patient", {'fields': ('first_name', 'last_name', 'email',
                                             'national_id', 'phone', 'birth_date')}),
    )

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj))
        if obj is not None:
            readonly.append('national_id')
        return readonly