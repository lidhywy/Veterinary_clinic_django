

from django.contrib import admin
from .models import PetOwner, Pet, Service, Employee, Appointment

@admin.register(PetOwner)
class PetOwnerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'phone_number']

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'pet_owner', 'breed']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['first_name']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['pet', 'employee', 'date_time']

# Настройки админки
admin.site.site_header = "Ветеринарная клиника"
admin.site.site_title = "Администрирование"
admin.site.index_title = "Панель управления"