from django.db import models

##Clase producto que uso como modelo


class Producto(models.Model):
    

    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=60)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    existencias = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return f'{self.nombre} ({self.marca})'
