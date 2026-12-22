from django.urls import path
from Mi.views import *

app_name='aa'
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain')
]