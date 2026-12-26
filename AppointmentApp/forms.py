from django import forms
from AppointmentApp.models import Appointment


class AppointmentModelForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'patient', 'appointment_date', 'duration_minutes',
                  'reason', 'status', 'prescription']
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
        