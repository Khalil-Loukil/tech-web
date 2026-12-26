from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
def date_of_birth_validator(value):
    from django.utils import timezone
    if value > timezone.now().date():
        raise ValidationError("Date of birth cannot be in the future.")

phone_validator = RegexValidator(regex=r'^\d{8}$', message="Phone number must be 8 digits.")


class User(AbstractUser):
    pass


class Doctor(User):
    license_number = models.CharField(max_length=20, unique=True)
    phone = models.CharField(max_length=8, unique=True)

    #configurer la relation many to many entre doctor et specialité
    specialités = models.ManyToManyField('Speciality', related_name='doctors')

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'


class Speciality(models.Model):
    name = models.CharField(max_length=100, unique=True)

    #affecter le comportement de la class Speciality : ordonnée par nom, nom au singulier et au pluriel dans l'admin
    class Meta:
        verbose_name = 'Speciality'
        verbose_name_plural = 'Specialities'
        ordering = ['name']

    def __str__(self):
        return self.name


class Patient(User):
    cin = models.CharField(max_length=8, unique=True)
    phone = models.CharField(max_length=8, unique=True)
    date_of_birth = models.DateField(null=True, blank=True, validators=[date_of_birth_validator])

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
        
        



    