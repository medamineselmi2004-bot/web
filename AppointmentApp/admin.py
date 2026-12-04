from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'appointment_date', 'doctor', 'patient', 'status', 'reason')
    list_filter = ('reason','status')
    list_per_page= 2
    list_editable =('status' , 'appointment_date')
    search_field=('status', 'reason')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets=(
        #fieldset title     field list
        ('Docteur/patient',{'fields':("doctor","patient")}),
        ('rdv description',{'fields':("reason","status")}),
        ('rdv dates',{'fields':("appointment_date","duration_minutes")}),
    )
    actions = ['confirmer', 'annuler', 'remettre_en_attente']

@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmer(self, request, queryset):
    nb = queryset.update(status=Appointment.Status.CONFIRMED)
    self.message_user(request, f"{nb} rendez-vous confirmé(s).", messages.SUCCESS)

@admin.action(description="Annuler les rendez-vous sélectionnés")
def annuler(self, request, queryset):
    nb = queryset.update(status=Appointment.Status.CANCELLED)
    self.message_user(request, f"{nb} rendez-vous annulé(s).", messages.WARNING)

@admin.action(description="Remettre en attente les rendez-vous sélectionnés")
def remettre_en_attente(self, request, queryset):
    nb = queryset.update(status=Appointment.Status.PENDING)
    self.message_user(request, f"{nb} rendez-vous remis en attente.", messages.INFO)