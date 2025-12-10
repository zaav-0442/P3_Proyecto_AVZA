from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in
from apps.compras.models import Carrito, ItemCarrito
from apps.productos.models import Producto
from .models import Perfil
from django.db.models.signals import post_save



@receiver(post_save, sender=User)
def crear_o_actualizar_perfil(sender, instance, created, **kwargs):
    if created:
        Perfil.objects.create(usuario=instance)
    else:
        instance.perfil.save()

@receiver(post_save, sender=User)
def crear_carrito(sender, instance, created, **kwargs):
    if created:
        Carrito.objects.create(usuario=instance)

@receiver(user_logged_in)
def merge_cart_on_login(sender, request, user, **kwargs):
    cart_session = request.session.get("cart", {})

    if not cart_session:
        return

    carrito, created = Carrito.objects.get_or_create(usuario=user, activo=True)

    for product_id, cantidad in cart_session.items():
        producto = Producto.objects.get(id=product_id)

        item, created = ItemCarrito.objects.get_or_create(
            carrito=carrito,
            producto=producto,
            defaults={"cantidad": cantidad, "subtotal": producto.precio * cantidad}
        )
        if not created:
            item.cantidad += cantidad
            item.subtotal = item.cantidad * producto.precio
            item.save()

    request.session["cart"] = {}