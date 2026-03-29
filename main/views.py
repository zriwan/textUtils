from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    with open('one.txt', 'r') as file:
        content = file.read()
    return HttpResponse(content)