from django import forms

from AccountAPP.models import Doctor, Patient, Speciality


class DoctorForm(forms.Form):
    license_number = forms.CharField(max_length=20)
    phone = forms.CharField(max_length=8)
    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)


class DoctorModelForm(forms.ModelForm):
    class Meta:
        model = Doctor
        exclude = ('password', 'last_login', 'is_superuser', 'is_staff',
                   'is_active', 'date_joined', 'groups', 'user_permissions')

class SpecialityModelForm(forms.ModelForm):
    class Meta:
        model = Speciality
        fields = ['name']

class PatientModelForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['username', 'first_name', 'last_name', 'email',
                  'cin', 'phone', 'date_of_birth']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }
        