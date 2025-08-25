
from django.urls import path
from .views import tasks_view

urlpatterns=[
    path('Tasks/',tasks_view, name='Tasks'),
]