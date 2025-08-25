from django.shortcuts import render
from .models import Tasks

# Create your views here.
def tasks_view(request):
    Tasks=Tasks.objects.all()

