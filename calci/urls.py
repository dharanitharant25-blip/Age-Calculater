from django.urls import path
from calci.views import *
app_name='calci'

urlpatterns=[
    path('agecalci/',agecalci,name='agecalci'),
]