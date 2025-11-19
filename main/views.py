# Create your views here - I do imdex and howtos
from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Главная страница</h1><p>ЗдорОво! Это корень сайта…</p>")

def django_howtos(request):
    return HttpResponse("""
    <h1>Django How To’s</h1>
    <h2>Рецепт добавления приложения в Django:</h2>
    <ol>
        <li>Создать приложение => python manage.py startapp <i>имя_приложения</i></li>
        <li>Добавить приложение в settings.py => в INSTALLED_APPS = [... </li>
        <li>Создать локальный urls.py в приложении => urlpatterns = [ - пути к страницам</li>
        <li>Подключить URLs в основном urls.py => path('', include('main.urls')), </li>
        <li>Создать функции views - с выводом содержания страниц</li>
    </ol>
    <a href="/">На главную</a>
    """)
