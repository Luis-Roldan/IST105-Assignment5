from django.urls import path
from . import views

app_name = 'puzzle'

urlpatterns = [
    path('', views.puzzle_view, name='index'),
]