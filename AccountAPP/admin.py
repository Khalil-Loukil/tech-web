from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Doctor, Patient, Speciality, User


class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


class PatientAdmin(UserAdmin):
    list_display = ('id', 'username', 'email', 'cin', 'phone', 'date_of_birth')
    search_fields = ('username', 'email', 'cin', 'phone')
    list_filter = ('date_of_birth',)
    list_per_page = 5
    ordering = ('id',)

    #Formulaire
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'cin', 'phone', 'date_of_birth')}),
        ('Permissions', {'fields': ('is_active', )}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )


class DoctorAdmin(UserAdmin):
    list_display = ('id', 'username', 'first_name', 'last_name', 'email', 'license_number', 'phone', 'get_specialites')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'license_number')
    list_filter = ('specialités', 'is_active')
    list_per_page = 5
    ordering = ('id',)
    filter_horizontal = ('specialités',)

    #Formulaire de modification
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        ('Professional info', {'fields': ('license_number', 'specialités')}),
        ('Permissions', {'fields': ('is_active', )}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    #Formulaire d'ajout
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'usable_password', 'password1', 'password2', 'license_number', 'phone'),
        }),
    )

    #Afficher les spécialités dans la liste (ManyToMany)
    @admin.display(description='Spécialités')
    def get_specialites(self, obj):
        return ", ".join(s.name for s in obj.specialités.all())


# Register your models here.
admin.site.register(Patient, PatientAdmin)
admin.site.register(User, UserAdmin)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Speciality, SpecialityAdmin)