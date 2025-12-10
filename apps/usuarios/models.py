from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    telefono = models.CharField(max_length=15, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    foto = models.ImageField(upload_to='usuarios/', blank=True, null=True)

    def __str__(self):
        return self.usuario.username


class Domicilio(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='domicilios')
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=10)
    principal = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.direccion}, {self.ciudad}"
