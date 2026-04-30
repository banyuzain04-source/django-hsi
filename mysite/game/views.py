from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def portal(request):
    return render(request, 'portal.html')


def moba(request):
    return render(request, 'moba.html')

def genshinimpact(request):
    return render(request, 'genshin.html')