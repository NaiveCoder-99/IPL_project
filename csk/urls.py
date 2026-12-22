from django.urls import path
from csk.views import *
app_name = 'cc'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain')
]