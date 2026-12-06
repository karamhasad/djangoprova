from django.db import models
from django.utils import timezone
from .models_professor import Professor
from .models_aluno import Aluno       

class Turma(models.Model):
    professor_id = models.ForeignKey(Professor, on_delete=models.CASCADE) #foreigney paciente
    aluno_id = models.ForeignKey(Aluno, on_delete=models.CASCADE) #foreigney medico
    data_criacao = models.DateTimeField(default=timezone.now) #data e hora da consulta
    ativa = models.BooleanField(default=True) #campo de exclusao logica
    observacao = models.TextField(blank=True) #anotação opcional..
    status = models.CharField(
        default='A',
        max_length=1,
        choices=[
            ('A', 'Andamento'),
            ('X', 'Cancelada'),
            ('C', 'Confirmada'),
            ('R', 'Realizada'),
        ],
    )
