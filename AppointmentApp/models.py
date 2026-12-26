from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from AccountAPP.models import Doctor, Patient

# Create your models here.
def validate_data(value):
    from django.utils import timezone
    if value < timezone.now():
        raise ValidationError("Appointment date cannot be in the past.")


class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=[('pen', 'Pending'), ('con', 'Confirmed'), ('canc', 'Canceled')], default='pen')
    duration_minutes = models.PositiveIntegerField(default=30, validators=[MinValueValidator(20, message='Duration must be at least 20 minutes'), MaxValueValidator(120, message='Duration must be at most 120 minutes')])
    appointment_date = models.DateTimeField(validators=[validate_data])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')

    class Meta:
        ordering = ['-appointment_date']
        constraints = [
            models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_doctor_appointment',
                                    violation_error_message="This doctor already has an appointment at this time.")
        ]

    def __str__(self):
        return f"{self.patient} - {self.doctor} ({self.appointment_date})"