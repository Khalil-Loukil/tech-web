from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment


class FilterByData(admin.SimpleListFilter):
    title = 'Appointment Date'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('this_week', 'This Week'),
            ('this_month', 'This Month'),
        )

    def queryset(self, request, queryset):
        now = timezone.now()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=now.date())
        elif self.value() == 'this_week':
            start_of_week = now - timedelta(days=now.weekday())
            end_of_week = start_of_week + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start_of_week.date(), end_of_week.date()))
        elif self.value() == 'this_month':
            start_of_month = now.replace(day=1)
            end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
            return queryset.filter(appointment_date__date__range=(start_of_month.date(), end_of_month.date()))


# Register your models here.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'doctor', 'patient', 'appointment_date', 'status')
    search_fields = ('doctor__username', 'patient__username', 'appointment_date')
    list_filter = (FilterByData,)
    list_per_page = 5
    ordering = ('id',)
    actions = ('change_status',)

    @admin.action(description='Change status to confirmed')
    def change_status(self, request, queryset):
        nb = queryset.update(status='con')
        self.message_user(request, f"{nb} appointment(s) status updated to confirmed.")
        