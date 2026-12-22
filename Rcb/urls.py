from django.urls import path
from Rcb.views import *

app_name='bb'
urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain')
]