from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, null=False)
    telefono = models.CharField(max_length=10, null=True)
    idPais = models.ForeignKey('Pais', on_delete=models.CASCADE, null=False)# no es factible que se elimine en Cascade
        

    def __str__(self):
        return self.nombre
    
class Pais(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
