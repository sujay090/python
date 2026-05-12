from django.urls import path
from testapp.views import * 

urlpatterns=[
path('about/',about),
path('contact/',contact),
path('services/',services),
path('greet/',greetings),
path('employees/',viewEmployees),
]