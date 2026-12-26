from django.urls import path
from .views import welcome, listDoctors, doctor_detail
from .views import DoctorListView, DoctorDetailView, DoctorCreateView, DoctorUpdateView, DoctorDeleteView
from .views import (SpecialityListView, SpecialityDetailView, SpecialityCreateView,
                    SpecialityUpdateView, SpecialityDeleteView)
from .views import PatientListView, PatientDetailView, PatientCreateView, PatientUpdateView, PatientDeleteView

urlpatterns = [
    path('welcome/', welcome, name='welcome'),

    # Doctor
    path('listDoctors/', listDoctors, name='doctor_list'),
    path('listDoctorsCBV/', DoctorListView.as_view(), name='doctor_list_cbv'),
    path('doctor/<int:pk>/detail/', doctor_detail, name='doctor_detail'),
    path('doctorCBV/<int:pk>/detail/', DoctorDetailView.as_view(), name='doctor_detail_cbv'),
    path('doctor/create/', DoctorCreateView.as_view(), name='doctor_create'),
    path('doctor/<int:pk>/update/', DoctorUpdateView.as_view(), name='doctor_update'),
    path('doctor/<int:pk>/delete/', DoctorDeleteView.as_view(), name='doctor_delete'),

    # Speciality
    path('specialities/', SpecialityListView.as_view(), name='speciality_list'),
    path('speciality/<int:pk>/detail/', SpecialityDetailView.as_view(), name='speciality_detail'),
    path('speciality/create/', SpecialityCreateView.as_view(), name='speciality_create'),
    path('speciality/<int:pk>/update/', SpecialityUpdateView.as_view(), name='speciality_update'),
    path('speciality/<int:pk>/delete/', SpecialityDeleteView.as_view(), name='speciality_delete'),

    # Patient
    path('patients/', PatientListView.as_view(), name='patient_list'),
    path('patient/<int:pk>/detail/', PatientDetailView.as_view(), name='patient_detail'),
    path('patient/create/', PatientCreateView.as_view(), name='patient_create'),
    path('patient/<int:pk>/update/', PatientUpdateView.as_view(), name='patient_update'),
    path('patient/<int:pk>/delete/', PatientDeleteView.as_view(), name='patient_delete'),
]
    