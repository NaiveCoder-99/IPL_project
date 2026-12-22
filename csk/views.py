from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def captain(request):
    return HttpResponse('<h1>Aye aye captain Dhoni</h1>')

def viceCaptain(request):
    return HttpResponse('<h2>Vice cap CSK</h2>')
