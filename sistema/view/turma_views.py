from django.http import HttpResponse
from django.shortcuts import render

def turma_view(request):
    print('Pagina turma funcionou')
    return HttpResponse('Pagina incial da turma')

