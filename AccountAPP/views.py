from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView

from .models import Doctor, Patient, Speciality
from .forms import DoctorModelForm, PatientModelForm, SpecialityModelForm


# Create your views here.
def welcome(request):
    name = "khalil"
    # return HttpResponse("<h1>Welcome to the Account App!</h1>")
    return render(request, 'account/welcome.html', {'n': name})


# ======================= DOCTOR =======================

def listDoctors(request):
    # select * from doctor
    doctors = Doctor.objects.all()
    return render(request, 'account/doctor/list.html', {'doctors': doctors})


class DoctorListView(ListView):
    model = Doctor
    template_name = 'account/doctor/list.html'
    context_object_name = 'doctors'


def doctor_detail(request, pk):
    doctor = Doctor.objects.get(id=pk)
    return render(request, 'account/doctor/detail.html', {'doctor': doctor})


class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'account/doctor/detail.html'
    context_object_name = 'doctor'


class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorModelForm
    template_name = 'account/doctor/forms.html'
    success_url = reverse_lazy('doctor_list')


class DoctorUpdateView(UpdateView):
    model = Doctor
    form_class = DoctorModelForm
    template_name = 'account/doctor/forms.html'
    success_url = reverse_lazy('doctor_list')


class DoctorDeleteView(DeleteView):
    model = Doctor
    template_name = 'account/doctor/delete.html'
    success_url = reverse_lazy('doctor_list')


# ======================= SPECIALITY =======================

class SpecialityListView(ListView):
    model = Speciality
    template_name = 'account/speciality/list.html'
    context_object_name = 'specialities'


class SpecialityDetailView(DetailView):
    model = Speciality
    template_name = 'account/speciality/detail.html'
    context_object_name = 'speciality'


class SpecialityCreateView(CreateView):
    model = Speciality
    form_class = SpecialityModelForm
    template_name = 'account/speciality/forms.html'
    success_url = reverse_lazy('speciality_list')


class SpecialityUpdateView(UpdateView):
    model = Speciality
    form_class = SpecialityModelForm
    template_name = 'account/speciality/forms.html'
    success_url = reverse_lazy('speciality_list')


class SpecialityDeleteView(DeleteView):
    model = Speciality
    template_name = 'account/speciality/delete.html'
    success_url = reverse_lazy('speciality_list')


# ======================= PATIENT =======================

class PatientListView(ListView):
    model = Patient
    template_name = 'account/patient/list.html'
    context_object_name = 'patients'


class PatientDetailView(DetailView):
    model = Patient
    template_name = 'account/patient/detail.html'
    context_object_name = 'patient'


class PatientCreateView(CreateView):
    model = Patient
    form_class = PatientModelForm
    template_name = 'account/patient/forms.html'
    success_url = reverse_lazy('patient_list')


class PatientUpdateView(UpdateView):
    model = Patient
    form_class = PatientModelForm
    template_name = 'account/patient/forms.html'
    success_url = reverse_lazy('patient_list')


class PatientDeleteView(DeleteView):
    model = Patient
    template_name = 'account/patient/delete.html'
    success_url = reverse_lazy('patient_list')
    