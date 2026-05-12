from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Question
import json

def save_question(request):
    if request.method=='POST':
        try:
           data=json.loads(request.body)
           que=data.get('que')
           option_a = data.get('option_a')
           option_b = data.get('option_b')
           option_c = data.get('option_c')
           option_d = data.get('option_d')
           correct_answer = data.get('correct_answer')
           if que and option_a and option_b and option_c and option_d and correct_answer:
               question = Question.objects.create(que=que,option_a=option_a,option_b=option_b,option_c=option_c,option_d=option_d,correct_answer=correct_answer)
               return JsonResponse({'message':'Form submited successfully'},status=200)
           else:
               return JsonResponse({'error':'Please fill in all fields'},status=400)
        except json.JSONDecodeError:
            return JsonResponse({'error':'Invalid JSON data'},status=400)
    return JsonResponse({'error':'Invalid request method'},status=405)

def get_question(request):
    questions = Question.objects.all()
    data = []
    for question in questions:
        data.append({
            'id': question.id,
            'que': question.que,
            'option_a': question.option_a,
            'option_b': question.option_b,
            'option_c': question.option_c,
            'option_d': question.option_d,
            'correct_answer': question.correct_answer
        })
    return JsonResponse(data, safe=False)