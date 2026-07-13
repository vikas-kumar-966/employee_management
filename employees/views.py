from django.shortcuts import render
from .models import Employee,Department


def employee_list(request):

    employees = Employee.objects.all()

    context = {
        "employees": employees
    }

    return render(request,"employees/employee_list.html",context)

def add_employee(request):

    departments = Department.objects.all()

    context = {
        "departments": departments
    }

    return render(request,"employees/employee_add.html",context)