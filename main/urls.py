from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),  # Корень сайта
    path('DJHT/', views.django_howtos, name='django_howtos'), # Страница с рецептами
    path('p3/', views.p3, name='p3'),
    path('p4/', views.p4, name='p4'),
]
