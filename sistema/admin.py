from django.contrib import admin
from . import models

@admin.register(models.Professor) 
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ('id','nome','email','telefone','ativo',)

@admin.register(models.Aluno)

class AlunoAdmin(admin.ModelAdmin):
    list_display = ('id','nome','email','telefone','ativo')

@admin.register(models.Turma)
class Turma(admin.ModelAdmin):
    list_display = ('id','aluno_id','professor_id','data_criacao','ativa','observacao', 'status' )