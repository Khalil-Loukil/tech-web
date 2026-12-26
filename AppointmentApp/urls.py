from django.urls import path
from .views import (AppointmentListView, AppointmentDetailView, AppointmentCreateView,
                    AppointmentUpdateView, AppointmentDeleteView)

urlpatterns = [
    path('list/', AppointmentListView.as_view(), name='appointment_list'),
    path('<int:pk>/detail/', AppointmentDetailView.as_view(), name='appointment_detail'),
    path('create/', AppointmentCreateView.as_view(), name='appointment_create'),
    path('<int:pk>/update/', AppointmentUpdateView.as_view(), name='appointment_update'),
    path('<int:pk>/delete/', AppointmentDeleteView.as_view(), name='appointment_delete'),
]
