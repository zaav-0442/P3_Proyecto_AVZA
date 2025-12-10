from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path("", views.dashboard, name="panel_dashboard"),

    # -------------------------
    # Productos
    # -------------------------
    path("productos/", views.productos_list, name="productos_list"),
    path("productos/nuevo/", views.producto_create, name="producto_create"),
    path("productos/<int:id>/editar/", views.producto_update, name="producto_update"),
    path("productos/<int:id>/eliminar/", views.producto_delete, name="producto_delete"),

    # -------------------------
    # Categorías
    # -------------------------
    path("categorias/", views.categorias_list, name="categorias_list"),
    path("categorias/<int:id>/", views.categoria_detail, name="categoria_detail"),
    path("categorias/nueva/", views.categoria_create, name="categoria_create"),
    path("categorias/<int:id>/editar/", views.categoria_update, name="categoria_update"),
    path("categorias/<int:id>/eliminar/", views.categoria_delete, name="categoria_delete"),

    # -------------------------
    # Usuarios (Perfil, Domicilio)
    # -------------------------
    path("usuarios/", views.perfiles_list, name="perfiles_list"),
    path("usuarios/<int:id>/editar/", views.perfil_update, name="perfil_update"),
    path("usuarios/create/", views.perfil_create, name="perfil_create"),
    path("usuarios/<int:id>/update/", views.perfil_update, name="perfil_update"),
    path("usuarios/<int:id>/delete/", views.perfil_delete, name="perfil_delete"),

    path("domicilios/", views.domicilios_list, name="domicilios_list"),
    path("domicilios/create/", views.domicilio_create, name="domicilio_create"),
    path("domicilios/<int:id>/", views.domicilio_detail, name="domicilio_detail"),
    path("domicilios/<int:id>/update/", views.domicilio_update, name="domicilio_update"),
    path("domicilios/<int:id>/delete/", views.domicilio_delete, name="domicilio_delete"),

    # -------------------------
    # Compras (Pedidos, Carritos, Items, Detalles)
    # -------------------------
    path("pedidos/", views.pedidos_list, name="pedidos_list"),
    path("pedidos/create/", views.pedido_create, name="pedido_create"),
    path("pedidos/<int:id>/update/", views.pedido_update, name="pedido_update"),
    path("pedidos/<int:id>/delete/", views.pedido_delete, name="pedido_delete"),
    path("pedidos/<int:id>/", views.pedido_detail, name="pedido_detail"),

    path("pedidos/<int:pedido_id>/detalles/create/", views.detallepedido_create, name="detallepedido_create"),
    path("detalles/<int:id>/update/", views.detallepedido_update, name="detallepedido_update"),
    path("detalles/<int:id>/delete/", views.detallepedido_delete, name="detallepedido_delete"),

    path("carritos/", views.carritos_list, name="carritos_list"),
    path("carritos/create/", views.carrito_create, name="carrito_create"),
    path("carritos/<int:id>/", views.carrito_detail, name="carrito_detail"),
    path("carritos/<int:id>/update/", views.carrito_update, name="carrito_update"),
    path("carritos/<int:id>/delete/", views.carrito_delete, name="carrito_delete"),

    path("items/", views.items_list, name="items_list"),
    path("detalles/", views.detalles_list, name="detalles_list"),

    # -------------------------
    # Pagos
    # -------------------------
    path("pagos/", views.pagos_list, name="pagos_list"),
    path("pagos/create/", views.pago_create, name="pago_create"),
    path("pagos/<int:id>/update/", views.pago_update, name="pago_update"),
    path("pagos/<int:id>/delete/", views.pago_delete, name="pago_delete"),
]
