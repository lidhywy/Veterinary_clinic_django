# from django.shortcuts import render
# from django.contrib import messages
# from .models import PetOwner, Pet, Appointment, Service, Employee
# from django.http import HttpResponse

# # Главная страница
# def homepage(request):
#     context = {
#         'total_pets': Pet.objects.count(),
#         'total_owners': PetOwner.objects.count(),
#         'today_appointments': Appointment.objects.today().count(),
#     }
#     return render(request, 'homesite.html', context)

# # Владельцы
# def owner_list(request):
#     owners = PetOwner.objects.all()
#     return render(request, 'owners/list.html', {'owners': owners})

# def owner_add(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         phone = request.POST.get('phone')
#         PetOwner.objects.create(first_name=name, phone=phone)
#         messages.success(request, 'Владелец добавлен')
#         return redirect('owner_list')
#     return render(request, 'owners/add.html')

# def owner_detail(request, pk):
#     owner = get_object_or_404(PetOwner, pk=pk)
#     pets = owner.pet_set.all()
#     return render(request, 'owners/detail.html', {'owner': owner, 'pets': pets})

# # Питомцы
# def pet_list(request):
#     pets = Pet.objects.select_related('owner')
#     return render(request, 'pets/list.html', {'pets': pets})

# def pet_add(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         owner_id = request.POST.get('owner')
#         breed = request.POST.get('breed')
        
#         owner = get_object_or_404(PetOwner, pk=owner_id)
#         Pet.objects.create(name=name, owner=owner, breed=breed)
#         messages.success(request, 'Питомец добавлен')
#         return redirect('pet_list')
    
#     owners = PetOwner.objects.all()
#     return render(request, 'pets/add.html', {'owners': owners})

# def pet_detail(request, pk):
#     pet = get_object_or_404(Pet, pk=pk)
#     appointments = pet.appointment_set.all()
#     return render(request, 'pets/detail.html', {'pet': pet, 'appointments': appointments})

# # Приёмы
# def appointment_list(request):
#     appointments = Appointment.objects.select_related('pet', 'employee')
#     return render(request, 'appointments/list.html', {'appointments': appointments})

# def appointment_add(request):
#     if request.method == 'POST':
#         pet_id = request.POST.get('pet')
#         employee_id = request.POST.get('employee')
#         date_time = request.POST.get('date_time')
#         diagnosis = request.POST.get('diagnosis')
        
#         pet = get_object_or_404(Pet, pk=pet_id)
#         employee = get_object_or_404(Employee, pk=employee_id)
        
#         appointment = Appointment.objects.create(
#             pet=pet,
#             employee=employee,
#             date_time=date_time,
#             diagnosis=diagnosis
#         )
        
#         services = request.POST.getlist('services')
#         appointment.services.set(services)
        
#         messages.success(request, 'Приём добавлен')
#         return redirect('appointment_list')
    
#     pets = Pet.objects.all()
#     employees = Employee.objects.all()
#     services = Service.objects.all()
    
#     return render(request, 'appointments/add.html', {
#         'pets': pets,
#         'employees': employees,
#         'services': services,
#     })

# def appointment_detail(request, pk):
#     appointment = get_object_or_404(Appointment, pk=pk)
#     return render(request, 'appointments/detail.html', {'appointment': appointment})

# def today_appointments(request):
#     from datetime import date
#     today = date.today()
#     appointments = Appointment.objects.filter(date_time__date=today)
#     return render(request, 'appointments/today.html', {
#         'appointments': appointments,
#         'today': today
#     })

from django.shortcuts import render
from .models import Pet, PetOwner, Appointment
from django.utils import timezone

def homepage(request):
    """Простая главная страница"""
    try:
        # Используем правильные фильтры
        today = timezone.now().date()
        
        context = {
            'total_pets': Pet.objects.count(),
            'total_owners': PetOwner.objects.count(),
            'today_appointments': Appointment.objects.filter(
                date_time__date=today
            ).count(),
        }
    except:
        # Если БД ещё не готова
        context = {
            'total_pets': 0,
            'total_owners': 0,
            'today_appointments': 0,
        }
    
    return render(request, 'homesite.html', context)