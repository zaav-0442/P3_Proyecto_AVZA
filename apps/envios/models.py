from django.db import models
from apps.compras.models import Pedido
from django.utils import timezone

# Create your models here.

class Envio(models.Model):
    ESTADOS_ENVIO = (
        ('en_transito', 'En tránsito'),
        ('entregado', 'Entregado'),
        ('devuelto', 'Devuelto'),
    )

    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE)
    empresa_envio = models.CharField(max_length=100)
    numero_guia = models.CharField(max_length=50, blank=True, null=True)
    costo_envio = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    fecha_envio = models.DateTimeField(blank=True, null=True)
    fecha_entrega = models.DateTimeField(blank=True, null=True)
    estado_envio = models.CharField(max_length=20, choices=ESTADOS_ENVIO, default='en_transito')

    def __str__(self):
        return f"Envío para Pedido {self.pedido.id}"
