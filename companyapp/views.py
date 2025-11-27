from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def homefunction(request):
    return HttpResponse("Hello my best friends")
