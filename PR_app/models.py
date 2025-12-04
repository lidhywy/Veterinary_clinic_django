from django.db import models

class PetOwner(models.Model):
    first_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.first_name} ({self.phone_number})"

class Breed(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Pet(models.Model):
    name = models.CharField(max_length=100)
    pet_owner = models.ForeignKey(PetOwner, on_delete=models.CASCADE, related_name='pets')
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.pet_owner.first_name})"

class Disease(models.Model):
    diagnosis = models.CharField(max_length=200, unique=True)
    
    def __str__(self):
        return self.diagnosis

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.first_name

class Service(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.name} - {self.price} ."

class VeterinaryClinic(models.Model):
    name = models.CharField(max_length=200, default="Ветеринарная клиника")
    address = models.CharField(max_length=300, blank=True, null=True)
    
    def __str__(self):
        return self.name

class Appointment(models.Model):
    pet_owner = models.ForeignKey(PetOwner, on_delete=models.CASCADE, related_name='appointments')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='appointments')
    veterinary_clinic = models.ForeignKey(VeterinaryClinic, on_delete=models.CASCADE, related_name='appointments')
    date_time = models.DateTimeField()
    diagnosis = models.ForeignKey(Disease, on_delete=models.SET_NULL, null=True, blank=True)
    services = models.ManyToManyField(Service, related_name='appointments', blank=True)
    
    class Meta:
        ordering = ['-date_time']
    
    def __str__(self):
        return f"Прием {self.pet.name} - {self.date_time.strftime('')}"

class EmployeeService(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='employee_services')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='service_employees')
    
    class Meta:
        unique_together = ['employee', 'service']
    
    def __str__(self):
        return f"{self.employee} - {self.service}"