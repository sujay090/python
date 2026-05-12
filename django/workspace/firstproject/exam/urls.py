from django.urls import path
from exam.views import * 
urlpatterns=[
path("api/save-question/",save_question),
path("api/get-question/",get_question)
]