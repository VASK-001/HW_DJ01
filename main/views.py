# Create your views here - I do imdex and howtos
from django.shortcuts import render
from django.http import HttpResponse

def index(request):
#    return HttpResponse("<h1>Главная страница</h1><p>ЗдорОво! Это корень сайта…</p>")
    return render(request, 'main/index.html')

def django_howtos(request):
    return render(request, 'main/howto.html')

def p3(request):
    return render(request, 'main/p3.html')

def p4(request):
    return render(request, 'main/p4.html')
