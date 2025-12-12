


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