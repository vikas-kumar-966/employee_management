from django.db import models
from django.contrib.auth.models import User

class Department(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Employee(models.Model):
    STATUS_CHOICES=[
        ("active","active"),
        ("inactive","inactive")
    ]

    user=models.OneToOneField(User,on_delete=models.CASCADE)
    employee_id=models.CharField(max_length=20,unique=True)
    phone=models.CharField(max_length=15)
    department=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True,blank=True)
    designation=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=10,decimal_places=2)

    joining_date=models.DateField()

    profile_image=models.ImageField(upload_to="employees/",blank=True,null=True)

    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default="active")
    def __str__(self):
        return f'{self.user.get_full_name()} ({self.employee_id})'
