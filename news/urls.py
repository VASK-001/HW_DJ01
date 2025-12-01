from django.urls import path
from . import views

urlpatterns = [
    path('', views.news_home, name='news_home'), # Стр news "На URL /news/ запусти ф-цию news_home"
]
