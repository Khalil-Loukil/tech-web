from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView
from .models import Appointment
from .forms import AppointmentModelForm

# Create your views here.


class AppointmentListView(ListView):
    model = Appointment
    template_name = 'appointment/list.html'
    context_object_name = 'appointments'


class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'appointment/detail.html'
    context_object_name = 'appointment'


class AppointmentCreateView(CreateView):
    model = Appointment
    form_class = AppointmentModelForm
    template_name = 'appointment/forms.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentUpdateView(UpdateView):
    model = Appointment
    form_class = AppointmentModelForm
    template_name = 'appointment/forms.html'
    success_url = reverse_lazy('appointment_list')


class AppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = 'appointment/delete.html'
    success_url = reverse_lazy('appointment_list')