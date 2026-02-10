from django.http import JsonResponse
from django.shortcuts import render #sirve para renderizar plantillas HTML

# Create your views here.
def myFirstView(request):
    data = {
        'name': 'diego',
        'age': 28}
    return render(request, 'index.html', data)
