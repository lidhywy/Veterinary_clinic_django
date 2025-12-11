from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Pet, PetOwner, Appointment, Service, Employee, Breed, Disease, VeterinaryClinic

def homepage(request):
    """Главная страница"""
    try:
        today = timezone.now().date()
        
        context = {
            'total_pets': Pet.objects.count(),
            'total_owners': PetOwner.objects.count(),
            'today_appointments': Appointment.objects.filter(
                date_time__date=today
            ).count(),
        }
    except:
        context = {
            'total_pets': 0,
            'total_owners': 0,
            'today_appointments': 0,
        }
    
    return render(request, 'homesite.html', context)

# === ВЛАДЕЛЬЦЫ ===
def owner_list(request):
    """Список владельцев"""
    owners = PetOwner.objects.all()
    return render(request, 'owner_list.html', {'owners': owners})

def owner_create(request):
    """Создать владельца"""
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        phone_number = request.POST.get('phone_number')
        PetOwner.objects.create(
            first_name=first_name,
            phone_number=phone_number
        )
        messages.success(request, 'Владелец добавлен')
        return redirect('vetclinic:owner_list')
    return render(request, 'owner_form.html')

def owner_detail(request, pk):
    """Детали владельца"""
    owner = get_object_or_404(PetOwner, pk=pk)
    pets = owner.pets.all()
    return render(request, 'owner_detail.html', {
        'owner': owner,
        'pets': pets
    })

def owner_update(request, pk):
    """Обновить владельца"""
    owner = get_object_or_404(PetOwner, pk=pk)
    if request.method == 'POST':
        owner.first_name = request.POST.get('first_name')
        owner.phone_number = request.POST.get('phone_number')
        owner.save()
        messages.success(request, 'Владелец обновлен')
        return redirect('vetclinic:owner_detail', pk=pk)
    return render(request, 'owner_form.html', {'owner': owner})

def owner_delete(request, pk):
    """Удалить владельца"""
    owner = get_object_or_404(PetOwner, pk=pk)
    if request.method == 'POST':
        owner.delete()
        messages.success(request, 'Владелец удален')
        return redirect('vetclinic:owner_list')
    return render(request, 'owner_confirm_delete.html', {'owner': owner})

# === ПИТОМЦЫ ===
def pet_list(request):
    """Список питомцев"""
    pets = Pet.objects.select_related('pet_owner', 'breed')
    return render(request, 'pet_list.html', {'pets': pets})

def pet_create(request):
    """Создать питомца"""
    if request.method == 'POST':
        name = request.POST.get('name')
        pet_owner_id = request.POST.get('pet_owner')
        breed_id = request.POST.get('breed')
        
        pet_owner = get_object_or_404(PetOwner, pk=pet_owner_id)
        breed = get_object_or_404(Breed, pk=breed_id) if breed_id else None
        
        Pet.objects.create(
            name=name,
            pet_owner=pet_owner,
            breed=breed
        )
        messages.success(request, 'Питомец добавлен')
        return redirect('vetclinic:pet_list')
    
    owners = PetOwner.objects.all()
    breeds = Breed.objects.all()
    return render(request, 'pet_form.html', {
        'owners': owners,
        'breeds': breeds
    })

def pet_detail(request, pk):
    """Детали питомца"""
    pet = get_object_or_404(Pet, pk=pk)
    appointments = pet.appointments.all()
    return render(request, 'pet_detail.html', {
        'pet': pet,
        'appointments': appointments
    })

def pets_by_owner(request, owner_id):
    """Питомцы владельца"""
    owner = get_object_or_404(PetOwner, pk=owner_id)
    pets = owner.pets.all()
    return render(request, 'pet_list.html', {
        'pets': pets,
        'owner': owner
    })

# === ПРИЁМЫ ===
def appointment_list(request):
    """Список приёмов"""
    appointments = Appointment.objects.select_related(
        'pet', 'employee', 'veterinary_clinic'
    ).prefetch_related('services')
    return render(request, 'appointment_list.html', {'appointments': appointments})

def appointment_create(request):
    """Создать приём"""
    if request.method == 'POST':
        # Обработка формы
        pass
    return render(request, 'appointment_form.html')

def today_appointments(request):
    """Приёмы на сегодня"""
    today = timezone.now().date()
    appointments = Appointment.objects.filter(date_time__date=today)
    return render(request, 'appointment_list.html', {
        'appointments': appointments,
        'today': today
    })

# === УСЛУГИ ===
def service_list(request):
    """Список услуг"""
    services = Service.objects.all()
    return render(request, 'service_list.html', {'services': services})

# === ЗАГЛУШКИ ДЛЯ ОСТАЛЬНЫХ ФУНКЦИЙ ===
def disease_list(request):
    return render(request, 'simple_list.html', {
        'title': 'Болезни',
        'items': Disease.objects.all()
    })

def breed_list(request):
    return render(request, 'simple_list.html', {
        'title': 'Породы',
        'items': Breed.objects.all()
    })

def employee_list(request):
    return render(request, 'simple_list.html', {
        'title': 'Сотрудники',
        'items': Employee.objects.all()
    })

def clinic_list(request):
    return render(request, 'simple_list.html', {
        'title': 'Клиники',
        'items': VeterinaryClinic.objects.all()
    })

def search(request):
    return render(request, 'search.html')

def daily_report(request):
    return render(request, 'report.html', {
        'title': 'Ежедневный отчет'
    })

# Заглушки для остальных функций (можно удалить или реализовать позже)
def pet_update(request, pk): return redirect('vetclinic:pet_list')
def pet_delete(request, pk): return redirect('vetclinic:pet_list')
def appointment_detail(request, pk): return redirect('vetclinic:appointment_list')
def appointment_update(request, pk): return redirect('vetclinic:appointment_list')
def appointment_delete(request, pk): return redirect('vetclinic:appointment_list')
def service_create(request): return redirect('vetclinic:service_list')
def service_detail(request, pk): return redirect('vetclinic:service_list')
def service_update(request, pk): return redirect('vetclinic:service_list')
def service_delete(request, pk): return redirect('vetclinic:service_list')
def disease_create(request): return redirect('vetclinic:disease_list')
def breed_create(request): return redirect('vetclinic:breed_list')
def employee_create(request): return redirect('vetclinic:employee_list')
def employee_detail(request, pk): return redirect('vetclinic:employee_list')
def clinic_create(request): return redirect('vetclinic:clinic_list')
def filter_appointments(request): return redirect('vetclinic:appointment_list')
def monthly_report(request): return render(request, 'vetclinic/report.html', {'title': 'Месячный отчет'})
def services_report(request): return render(request, 'vetclinic/report.html', {'title': 'Отчет по услугам'})