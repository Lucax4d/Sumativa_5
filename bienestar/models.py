from django.db import models

class Actividad(models.Model):
    nombre = models.CharField(max_length=20)
    actividad = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre

class EstadoAnimo(models.Model):
    nombre = models.CharField(max_length=20)
    estado = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre

class RutinaBienestar(models.Model):
    nombre_persona = models.CharField(max_length=100, unique=True)
    actividades = models.ForeignKey(Actividad, on_delete=models.CASCADE)
    estado_de_animo = models.ForeignKey(EstadoAnimo, on_delete=models.CASCADE)
    duracion_aprox  = models.PositiveIntegerField()
    lugar = models.CharField(max_length=20)
    portada = models.ImageField(upload_to='rutinabienestar/', null=True, blank=True)
    nota_personal = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre_persona
