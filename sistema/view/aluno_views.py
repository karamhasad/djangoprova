from django.http import HttpResponse
from django.shortcuts import render

def aluno_view(request):
    print('Pagina aluno funcionou')
    return HttpResponse('Pagina incial do aluno')

