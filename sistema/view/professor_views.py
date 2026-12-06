from django.http import HttpResponse
from django.shortcuts import render

def professor_view(request):
    print('Pagina professor funcionou')
    return HttpResponse('Pagina incial do professor')

