
# from django.urls import path
# from . import views
# from .views import pet_list, appointment_list, owner_list, service_list

# app_name = 'vetclinic'

# urlpatterns = [
#     # # Главная страница
#     # path('', views.index, name='index'),
    
#     # Владельцы питомцев
#     path('PetOwner/', owner_list.owner_list, name='owner_list'),
#     path('PetOwner/create/', owner_list.owner_create, name='owner_create'),
#     path('PetOwner/<int:pk>/', owner_list.owner_detail, name='owner_detail'),
#     path('PetOwner/<int:pk>/edit/', owner_list.owner_update, name='owner_update'),
#     path('PetOwner/<int:pk>/delete/', owner_list.owner_delete, name='owner_delete'),
    
#     # Питомцы
#     path('pets/', pet_list.pet_list, name='pet_list'),
#     path('pets/create/', pet_list.pet_create, name='pet_create'),
#     path('pets/<int:pk>/', pet_list.pet_detail, name='pet_detail'),
#     path('pets/<int:pk>/edit/', pet_list.pet_update, name='pet_update'),
#     path('pets/<int:pk>/delete/', pet_list.pet_delete, name='pet_delete'),
#     path('owners/<int:owner_id>/pets/', pet_list.pets_by_owner, name='pets_by_owner'),
    
#     # Записи на прием
#     path('appointments/', appointment_list.appointment_list, name='appointment_list'),
#     path('appointments/create/', appointment_list.appointment_create, name='appointment_create'),
#     path('appointments/<int:pk>/', appointment_list.appointment_detail, name='appointment_detail'),
#     path('appointments/<int:pk>/edit/', appointment_list.appointment_update, name='appointment_update'),
#     path('appointments/<int:pk>/delete/', appointment_list.appointment_delete, name='appointment_delete'),
#     path('appointments/calendar/', appointment_list.appointment_calendar, name='appointment_calendar'),
#     path('appointments/today/', appointment_list.today_appointments, name='today_appointments'),
    
#     # Услуги
#     path('services/', service_list.service_list, name='service_list'),
#     path('services/create/', service_list.service_create, name='service_create'),
#     path('services/<int:pk>/', service_list.service_detail, name='service_detail'),
#     path('services/<int:pk>/edit/', service_list.service_update, name='service_update'),
#     path('services/<int:pk>/delete/', service_list.service_delete, name='service_delete'),
    
#     # Болезни
#     path('diseases/', views.disease_list, name='disease_list'),
#     path('diseases/create/', views.disease_create, name='disease_create'),
    
#     # Породы
#     path('breeds/', views.breed_list, name='breed_list'),
#     path('breeds/create/', views.breed_create, name='breed_create'),
    
#     # Сотрудники
#     path('employees/', views.employee_list, name='employee_list'),
#     path('employees/create/', views.employee_create, name='employee_create'),
#     path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    
#     # Клиники
#     path('clinics/', views.clinic_list, name='clinic_list'),
#     path('clinics/create/', views.clinic_create, name='clinic_create'),
    
#     # Поиск и фильтрация
#     path('search/', views.search, name='search'),
#     path('appointments/filter/', appointment_list.filter_appointments, name='filter_appointments'),
    
#     # Отчеты
#     path('reports/daily/', views.daily_report, name='daily_report'),
#     path('reports/monthly/', views.monthly_report, name='monthly_report'),
#     path('reports/services/', views.services_report, name='services_report'),
# ]

# from django.urls import path
# from . import views
# from django.contrib.auth.decorators import login_required

# app_name = 'vetclinic'

# urlpatterns = [
#     # Главная страница
#     path('', views.homepage, name='homepage'),
    
#     # Владельцы питомцев
#     path('PetOwner/', views.owner_list, name='owner_list'),
#     path('PetOwner/create/', views.owner_create, name='owner_create'),
#     path('PetOwner/<int:pk>/', views.owner_detail, name='owner_detail'),
#     path('PetOwner/<int:pk>/edit/', views.owner_update, name='owner_update'),
#     path('PetOwner/<int:pk>/delete/', views.owner_delete, name='owner_delete'),
    
#     # Питомцы
#     path('pets/', views.pet_list, name='pet_list'),
#     path('pets/create/', views.pet_create, name='pet_create'),
#     path('pets/<int:pk>/', views.pet_detail, name='pet_detail'),
#     path('pets/<int:pk>/edit/', views.pet_update, name='pet_update'),
#     path('pets/<int:pk>/delete/', views.pet_delete, name='pet_delete'),
#     path('owners/<int:owner_id>/pets/', views.pets_by_owner, name='pets_by_owner'),
    
#     # Записи на прием
#     path('appointments/', views.appointment_list, name='appointment_list'),
#     path('appointments/create/', views.appointment_create, name='appointment_create'),
#     path('appointments/<int:pk>/', views.appointment_detail, name='appointment_detail'),
#     path('appointments/<int:pk>/edit/', views.appointment_update, name='appointment_update'),
#     path('appointments/<int:pk>/delete/', views.appointment_delete, name='appointment_delete'),
#     path('appointments/today/', views.today_appointments, name='today_appointments'),
    
#     # Услуги
#     path('services/', views.service_list, name='service_list'),
#     path('services/create/', views.service_create, name='service_create'),
#     path('services/<int:pk>/', views.service_detail, name='service_detail'),
#     path('services/<int:pk>/edit/', views.service_update, name='service_update'),
#     path('services/<int:pk>/delete/', views.service_delete, name='service_delete'),
    
#     # Для остальных маршрутов - простые заглушки
#     path('diseases/', views.disease_list, name='disease_list'),
#     path('breeds/', views.breed_list, name='breed_list'),
#     path('employees/', views.employee_list, name='employee_list'),
#     path('clinics/', views.clinic_list, name='clinic_list'),
#     path('search/', views.search, name='search'),
#     path('reports/daily/', views.daily_report, name='daily_report'),
# ]


# PR_app/urls.py
from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required

app_name = 'vetclinic'

urlpatterns = [
    # Главная страница
    path('', views.homepage, name='homepage'),  # Имя маршрута 'homepage'
    
    # Владельцы питомцев
    path('PetOwner/', views.owner_list, name='owner_list'),
    path('PetOwner/create/', views.owner_create, name='owner_create'),
    path('PetOwner/<int:pk>/', views.owner_detail, name='owner_detail'),
    path('PetOwner/<int:pk>/edit/', views.owner_update, name='owner_update'),
    path('PetOwner/<int:pk>/delete/', views.owner_delete, name='owner_delete'),
    
    # Питомцы
    path('pets/', views.pet_list, name='pet_list'),
    path('pets/create/', views.pet_create, name='pet_create'),
    path('pets/<int:pk>/', views.pet_detail, name='pet_detail'),
    
    # Записи на прием
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/today/', views.today_appointments, name='today_appointments'),
    
    # Услуги
    path('services/', views.service_list, name='service_list'),
    
    # Остальные маршруты
    path('diseases/', views.disease_list, name='disease_list'),
    path('breeds/', views.breed_list, name='breed_list'),
    path('employees/', views.employee_list, name='employee_list'),
    path('clinics/', views.clinic_list, name='clinic_list'),
]