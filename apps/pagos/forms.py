from django import forms
from .models import Pago

class PagoCreateForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ["pedido", "metodo", "confirmado"]

class PagoEditForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ["pedido", "usuario", "metodo", "monto", "confirmado"]



