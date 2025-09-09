from django.db import models

from administracion.models import User

# Create your models here.
class Venta(models.Model):
    numero_venta = models.IntegerField()
    cantidad_producto = models.IntegerField()
    costo = models.FloatField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    