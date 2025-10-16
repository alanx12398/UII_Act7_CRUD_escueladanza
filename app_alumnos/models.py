from django.db import models

# Create your models here.

class Alumno(models.Model):
    nombre = models.CharField(max_length=50)
    correo = models.CharField(max_length=50)
    def __str__(self):
        return f'Alumno: {self.nombre} {self.correo}'
