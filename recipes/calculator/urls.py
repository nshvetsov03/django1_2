from django.urls import path
from . import views

app_name = 'calculator'

urlpatterns = [
    path('<str:recipe_name>/', views.recipe_detail, name='recipe_detail'),
]