# from django.contrib import admin
# from django.utils.html import format_html
# from .models import PetOwner, Pet, Service, Employee, Appointment

# @admin.register(PetOwner)
# class PetOwnerAdmin(admin.ModelAdmin):
#     list_display = ['first_name', 'phone', 'pet_count', 'last_appointment']
#     list_filter = ['first_name']
#     search_fields = ['first_name', 'phone']
    
#     def pet_count(self, obj):
#         return obj.pet_set.count()
#     pet_count.short_description = 'Кол-во питомцев'
    
#     def last_appointment(self, obj):
#         last = obj.pet_set.first().appointment_set.last() if obj.pet_set.first() else None
#         return last.date_time if last else '-'
#     last_appointment.short_description = 'Последний приём'

# @admin.register(Pet)
# class PetAdmin(admin.ModelAdmin):
#     list_display = ['name', 'owner_name', 'breed', 'appointment_count']
#     list_filter = ['breed']
#     search_fields = ['name', 'owner__first_name']
    
#     def owner_name(self, obj):
#         return obj.owner.first_name
#     owner_name.short_description = 'Владелец'
    
#     def appointment_count(self, obj):
#         return obj.appointment_set.count()
#     appointment_count.short_description = 'Приёмов'

# @admin.register(Service)
# class ServiceAdmin(admin.ModelAdmin):
#     list_display = ['name', 'price', 'appointment_count']
#     search_fields = ['name']
    
#     def appointment_count(self, obj):
#         return obj.appointment_set.count()
#     appointment_count.short_description = 'Назначений'

# @admin.register(Employee)
# class EmployeeAdmin(admin.ModelAdmin):
#     list_display = ['name', 'today_appointments', 'total_appointments']
#     search_fields = ['name']
    
#     def today_appointments(self, obj):
#         from datetime import date
#         return obj.appointment_set.filter(date_time__date=date.today()).count()
#     today_appointments.short_description = 'Приёмов сегодня'
    
#     def total_appointments(self, obj):
#         return obj.appointment_set.count()
#     total_appointments.short_description = 'Всего приёмов'

# @admin.register(Appointment)
# class AppointmentAdmin(admin.ModelAdmin):
#     list_display = ['pet_info', 'employee_name', 'date_time', 'services_list', 'diagnosis_short']
#     list_filter = ['date_time', 'employee']
#     search_fields = ['pet__name', 'pet__owner__first_name', 'diagnosis']
#     date_hierarchy = 'date_time'
    
#     def pet_info(self, obj):
#         return format_html('<b>{}</b><br><small>{}</small>', 
#                           obj.pet.name, 
#                           obj.pet.owner.first_name)
#     pet_info.short_description = 'Питомец / Владелец'
    
#     def employee_name(self, obj):
#         return obj.employee.name
#     employee_name.short_description = 'Врач'
    
#     def services_list(self, obj):
#         services = obj.services.all()
#         if services:
#             return ", ".join([s.name for s in services])
#         return "-"
#     services_list.short_description = 'Услуги'
    
#     def diagnosis_short(self, obj):
#         return obj.diagnosis[:50] + "..." if len(obj.diagnosis) > 50 else obj.diagnosis
#     diagnosis_short.short_description = 'Диагноз'
    
#     # Действия администратора
#     actions = ['duplicate_appointment']
    
#     def duplicate_appointment(self, request, queryset):
#         for appointment in queryset:
#             # Создаем копию приёма
#             new_appointment = Appointment.objects.create(
#                 pet=appointment.pet,
#                 employee=appointment.employee,
#                 date_time=appointment.date_time,
#                 diagnosis=appointment.diagnosis,
#             )
#             new_appointment.services.set(appointment.services.all())
#             self.message_user(request, f"Приём для {appointment.pet.name} скопирован")
#     duplicate_appointment.short_description = "Копировать выбранные приёмы"

# # Панель управления на главной
# admin.site.site_header = "Ветеринарная клиника - Сургут"
# admin.site.site_title = "Администрирование клиники"
# admin.site.index_title = "Панель управления"

# from django.contrib import admin
# from .models import *

# @admin.register(PetOwner)
# class PetOwnerAdmin(admin.ModelAdmin):
#     list_display = ['first_name', 'phone_number']

# @admin.register(Pet)
# class PetAdmin(admin.ModelAdmin):
#     list_display = ['name', 'owner', 'breed']

# @admin.register(Breed)
# class BreedAdmin(admin.ModelAdmin):
#     list_display = ['name']

# @admin.register(Disease)
# class DiseaseAdmin(admin.ModelAdmin):
#     list_display = ['diagnosis']

# @admin.register(Service)
# class ServiceAdmin(admin.ModelAdmin):
#     list_display = ['name', 'price']

# @admin.register(Employee)
# class EmployeeAdmin(admin.ModelAdmin):
#     list_display = ['name']

# @admin.register(VeterinaryClinic)
# class ClinicAdmin(admin.ModelAdmin):
#     list_display = ['name', 'address']

# @admin.register(Appointment)
# class AppointmentAdmin(admin.ModelAdmin):
#     list_display = ['pet', 'employee', 'date_time']

# # Настройки админки
# admin.site.site_header = "Ветеринарная клиника"
# admin.site.site_title = "Администрирование"
# admin.site.index_title = "Панель управления"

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