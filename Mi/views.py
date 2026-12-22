from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(request):
    return HttpResponse('Rohit Sharma')

def viceCaptain(request):
    return HttpResponse('Hardik pandya')
    
