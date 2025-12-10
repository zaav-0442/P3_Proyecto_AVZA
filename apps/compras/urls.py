from django.urls import path
from . import views

urlpatterns = [
    path("", views.vista_carrito, name="carrito"),
    path("agregar/<int:producto_id>/", views.agregar_producto, name="agregar_carrito"),
    path("disminuir/<int:item_id>/", views.disminuir_producto, name="disminuir_carrito"),
    path("eliminar/<int:item_id>/", views.eliminar_producto, name="eliminar_carrito"),
    path("checkout/", views.checkout, name="checkout"),
    path("pedido-exitoso/<int:pedido_id>/", views.pedido_exitoso, name="pedido_exitoso"),
]


