from django.http import JsonResponse
from django.shortcuts import render

from core.erp.models import Category #sirve para renderizar plantillas HTML

# Create your views here.
def myFirstView(request):
    data = {
        'name': 'diego',
        'age': 28,
        'categories': Category.objects.all(),
        }
    return render(request, 'index.html', data)
