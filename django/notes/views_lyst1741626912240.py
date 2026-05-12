from django.shortcuts import render
from django.http import HttpResponse
class Question:
    def __init__(self,que,a,b,c,d):
        self.que=que
        self.a=a
        self.b=b
        self.c=c
        self.d=d
    
def testpaper(request):
    questions=[
        Question("Who developed C language?","Dennis Ritchie","Bill Gates","Bjarne Stroustrup","Guido Van Rossum"),
        Question("Who developed C++ language?","Dennis Ritchie","Bill Gates","Bjarne Stroustrup","Guido Van Rossum"),
        Question("Who developed Python language?","Dennis Ritchie","Bill Gates","Bjarne Stroustrup","Guido Van Rossum"),
        Question("Who developed Java language?","Dennis Ritchie","James Gosling","Bjarne Stroustrup","Guido Van Rossum"),
        Question("Who developed Javascript language?","Brendan Eich","Bill Gates","Bjarne Stroustrup","Guido Van Rossum"),
    ]
    
    data={'questions':questions}
    return render(request,'testpaper.html',data)

def result(request):
    return HttpResponse("Result")
