from django.contrib import admin

from .models import models

@admin.register(models.Paciente) #Registrando a classe paciente no portal do Python. 
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('id','nome','email', 'telefone','ativo',)

@admin.register(models.Medico)

class MedicoAdmin(admin.ModelAdmin):
    list_display = ('id','nome','email','telefone','especialidade','crm','ativo')

@admin.register(models.Consulta)
class Consulta(admin.ModelAdmin):
    list_display = ('id','paciente_id','medico_id','data_consulta','ativa','observacao', 'status' )