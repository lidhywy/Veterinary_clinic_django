
from django.urls import path
from . import views
from .views import pet_views, appointment_views, owner_views, service_views

app_name = 'vetclinic'

urlpatterns = [
    # Главная страница
    path('', views.index, name='index'),
    
    # Владельцы питомцев
    path('owners/', owner_views.owner_list, name='owner_list'),
    path('owners/create/', owner_views.owner_create, name='owner_create'),
    path('owners/<int:pk>/', owner_views.owner_detail, name='owner_detail'),
    path('owners/<int:pk>/edit/', owner_views.owner_update, name='owner_update'),
    path('owners/<int:pk>/delete/', owner_views.owner_delete, name='owner_delete'),
    
    # Питомцы
    path('pets/', pet_views.pet_list, name='pet_list'),
    path('pets/create/', pet_views.pet_create, name='pet_create'),
    path('pets/<int:pk>/', pet_views.pet_detail, name='pet_detail'),
    path('pets/<int:pk>/edit/', pet_views.pet_update, name='pet_update'),
    path('pets/<int:pk>/delete/', pet_views.pet_delete, name='pet_delete'),
    path('owners/<int:owner_id>/pets/', pet_views.pets_by_owner, name='pets_by_owner'),
    
    # Записи на прием
    path('appointments/', appointment_views.appointment_list, name='appointment_list'),
    path('appointments/create/', appointment_views.appointment_create, name='appointment_create'),
    path('appointments/<int:pk>/', appointment_views.appointment_detail, name='appointment_detail'),
    path('appointments/<int:pk>/edit/', appointment_views.appointment_update, name='appointment_update'),
    path('appointments/<int:pk>/delete/', appointment_views.appointment_delete, name='appointment_delete'),
    path('appointments/calendar/', appointment_views.appointment_calendar, name='appointment_calendar'),
    path('appointments/today/', appointment_views.today_appointments, name='today_appointments'),
    
    # Услуги
    path('services/', service_views.service_list, name='service_list'),
    path('services/create/', service_views.service_create, name='service_create'),
    path('services/<int:pk>/', service_views.service_detail, name='service_detail'),
    path('services/<int:pk>/edit/', service_views.service_update, name='service_update'),
    path('services/<int:pk>/delete/', service_views.service_delete, name='service_delete'),
    
    # Болезни
    path('diseases/', views.disease_list, name='disease_list'),
    path('diseases/create/', views.disease_create, name='disease_create'),
    
    # Породы
    path('breeds/', views.breed_list, name='breed_list'),
    path('breeds/create/', views.breed_create, name='breed_create'),
    
    # Сотрудники
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    
    # Клиники
    path('clinics/', views.clinic_list, name='clinic_list'),
    path('clinics/create/', views.clinic_create, name='clinic_create'),
    
    # Поиск и фильтрация
    path('search/', views.search, name='search'),
    path('appointments/filter/', appointment_views.filter_appointments, name='filter_appointments'),
    
    # Отчеты
    path('reports/daily/', views.daily_report, name='daily_report'),
    path('reports/monthly/', views.monthly_report, name='monthly_report'),
    path('reports/services/', views.services_report, name='services_report'),
]