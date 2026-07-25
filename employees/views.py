from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee,Department
from django.contrib.auth.models import User
from django.contrib import messages



def employee_list(request):

    employees = Employee.objects.all()

    context = {
        "employees": employees
    }

    return render(request,"employees/employee_list.html",context)

def add_employee(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        email=request.POST.get('email')
        employee_id=request.POST.get('employee_id')
        phone=request.POST.get('phone')
        department_id=request.POST.get('department')
        designation=request.POST.get('designation')
        salary=request.POST.get('salary')
        joining_date=request.POST.get('joining_date')
        status = request.POST.get("status")

        profile_image = request.FILES.get("profile_image")

        if User.objects.filter(username=username).exists():
            messages.error(request,'username already exists')
            return redirect('add_employee')

        user=User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )

        department=Department.objects.get(id=department_id)

        Employee.objects.create(
            user=user,
            employee_id=employee_id,
            phone=phone,
            department=department,
            designation=designation,
            salary=salary,
            joining_date=joining_date,
            profile_image=profile_image,
            status=status
        )

        messages.success(request,'Employee added successfully')
        return redirect('employee_list')

    departments=Department.objects.all()
    context={
        'departments': departments
    }

    return render(request,"employees/employee_add.html",context)


def edit_employee(request, id):

    employee = get_object_or_404(Employee, id=id)

    departments = Department.objects.all()

    if request.method == "POST":

        employee.user.first_name = request.POST.get("first_name")
        employee.user.last_name = request.POST.get("last_name")
        employee.user.email = request.POST.get("email")

        employee.user.save()

        employee.phone = request.POST.get("phone")

        employee.department = Department.objects.get(
            id=request.POST.get("department")
        )

        employee.designation = request.POST.get("designation")

        employee.salary = request.POST.get("salary")

        employee.joining_date = request.POST.get("joining_date")

        employee.status = request.POST.get("status")

        if request.FILES.get("profile_image"):
            employee.profile_image = request.FILES.get("profile_image")

        employee.save()

        messages.success(request, "Employee Updated Successfully")

        return redirect("employee_list")

    context = {

        "employee": employee,

        "departments": departments

    }

    return render(
        request,
        "employees/employee_edit.html",
        context
    )

def delete_employee(request, id):

    employee = get_object_or_404(Employee, id=id)

    user = employee.user

    employee.delete()

    user.delete()

    messages.success(request, "Employee Deleted Successfully")

    return redirect("employee_list")