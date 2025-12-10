from django import forms
from django.apps import apps
from django.forms import inlineformset_factory
from apps.productos.models import Producto
from .models import Pedido, Carrito, ItemCarrito, DetallePedido

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["usuario", "estado", "metodo_pago", "domicilio_envio"]

class DetallePedidoForm(forms.ModelForm):
    class Meta:
        model = DetallePedido
        fields = ["producto", "cantidad"]
        widgets = {
            "producto": forms.Select(attrs={"class": "form-control product-select"}),
            "cantidad": forms.NumberInput(attrs={"class": "form-control cantidad-input", "min": 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["producto"].queryset = Producto.objects.all()
        self.fields["producto"].widget = forms.Select(
            choices=[(p.id, f"{p.nombre} (${p.precio})") for p in Producto.objects.all()],
            attrs={"class": "product-select"}
        )

class CarritoForm(forms.ModelForm):
    class Meta:
        model = Carrito
        fields = ["usuario", "activo"]

ItemCarritoFormSet = inlineformset_factory(
    Carrito, ItemCarrito,
    fields=["producto", "cantidad"],
    extra=1,
    can_delete=True
)

class DetallePedidoForm(forms.ModelForm):
    class Meta:
        model = DetallePedido
        fields = ["producto", "cantidad"]

    def save(self, commit=True, pedido=None):
        detalle = super().save(commit=False)

        if pedido is not None:
            detalle.pedido = pedido

        if detalle.producto:
            detalle.precio_unitario = detalle.producto.precio
            detalle.subtotal = detalle.cantidad * detalle.precio_unitario

        if commit:
            detalle.save()
        return detalle


