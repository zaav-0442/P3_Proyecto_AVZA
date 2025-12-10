from django.db import models
from django.contrib.auth.models import User
from apps.compras.models import Pedido

# Create your models here.

class Pago(models.Model):
    METODOS = [
        ('TARJETA', 'Tarjeta de crédito/débito'),
        ('PAYPAL', 'PayPal'),
        ('TRANSFERENCIA', 'Transferencia bancaria'),
    ]

    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name='pago')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    metodo = models.CharField(max_length=20, choices=METODOS)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago = models.DateTimeField(auto_now_add=True)
    confirmado = models.BooleanField(default=False)

    def __str__(self):
        return f"Pago {self.metodo} - {self.monto} ({'OK' if self.confirmado else 'Pendiente'})"
