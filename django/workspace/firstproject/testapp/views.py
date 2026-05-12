from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.template import loader
from testapp.models import Employee
def greetings(req):
    return HttpResponse("Good Evening!")
def about(req):
    return HttpResponse("About Page")
def contact(req):
    # res=render(req,'contact.html')
    # or
    template = loader.get_template('contact.html')
    result = template.render()
    return HttpResponse(result)
def services(req):
    return HttpResponse("Services Page")

def viewEmployees(req):
   employees = Employee.objects.filter(esalary__gt=22000).values()
   return render(req, 'employees.html', {'employees': employees})

def createEmployee(req):
    e = Employee()
    e.eid = req.POST["eno"]
    e.name = req.POST['ename']
    e.salary = req.POST['esal']
    e.save()
    return HttpResponseRedirect('/employees/')