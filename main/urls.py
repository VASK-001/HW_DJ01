from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),  # Корень сайта
    path('django-howtos/', views.django_howtos, name='django_howtos'),  # Страница с рецептами
]
