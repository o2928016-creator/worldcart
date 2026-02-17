from django.shortcuts import render
from .models import Pagoda

def index(request):
    pagodas = Pagoda.objects.all()
    return render(request, 'main/index.html', {'pagodas': pagodas})
