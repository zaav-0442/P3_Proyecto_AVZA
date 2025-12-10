from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import UserChangeForm
from django.http import HttpResponseForbidden
from django.forms import modelformset_factory

# Importar modelos
from apps.productos.models import Producto, Categoria
from apps.compras.models import Pedido, Carrito, DetallePedido, ItemCarrito
from apps.pagos.models import Pago
from apps.usuarios.models import Perfil, Domicilio

# Importar formularios
from apps.productos.forms import ProductoForm, CategoriaForm
from apps.usuarios.forms import RegistroForm, LoginForm, PerfilForm, DomicilioForm, PerfilRegisterForm
from apps.compras.forms import PedidoForm, CarritoForm, DetallePedidoForm, ItemCarritoFormSet
from apps.pagos.forms import PagoCreateForm, PagoEditForm

from apps.compras.views import DetallePedidoFormSet



# -------------------------
# Dashboard
# -------------------------
@login_required
def dashboard(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("No tienes permiso para acceder al panel.")

    stats = {
        "total_productos": Producto.objects.count(),
        "total_categorias": Categoria.objects.count(),
        "total_pedidos": Pedido.objects.count(),
        "total_pagos": Pago.objects.count(),
        "total_usuarios": Perfil.objects.count(),
        "total_carritos": Carrito.objects.count(),
        "total_domicilios": Domicilio.objects.count(),
    }
    return render(request, "panel_admin/dashboard.html", stats)




# -------------------------
# CRUD Productos
# -------------------------
@login_required
def productos_list(request):
    productos = Producto.objects.all()
    return render(request, "panel_admin/productos/productos_list.html", {"productos": productos})

def categoria_detail(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    productos = categoria.productos.all()
    return render(request, "panel_admin/categorias/detail.html", {
        "categoria": categoria,
        "productos": productos,
    })

@login_required
def producto_create(request):
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("productos_list")
    else:
        form = ProductoForm()
    return render(request, "panel_admin/productos/producto_form.html", {"form": form})

@login_required
def producto_update(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("productos_list")
    else:
        form = ProductoForm(instance=producto)
    return render(request, "panel_admin/productos/producto_form.html", {"form": form})

@login_required
def producto_delete(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect("productos_list")




# -------------------------
# CRUD Categorías
# -------------------------
@login_required
def categorias_list(request):
    categorias = Categoria.objects.all()
    return render(request, "panel_admin/categorias/categorias_list.html", {"categorias": categorias})

@login_required
def categoria_create(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("categorias_list")
    else:
        form = CategoriaForm()
    return render(request, "panel_admin/categorias/categorias_form.html", {"form": form})

@login_required
def categoria_update(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == "POST":
        form = CategoriaForm(request.POST, request.FILES, instance=categoria)
        if form.is_valid():
            form.save()
            return redirect("categorias_list")
    else:
        form = CategoriaForm(instance=categoria)
    return render(request, "panel_admin/categorias/categorias_form.html", {"form": form})

@login_required
def categoria_delete(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    categoria.delete()
    return redirect("categorias_list")




# -------------------------
# CRUD Usuarios (Perfil, Domicilio)
# -------------------------
@login_required
def perfiles_list(request):
    perfiles = Perfil.objects.all()
    return render(request, "panel_admin/perfiles/perfiles_list.html", {"perfiles": perfiles})

def perfil_create(request):
    if request.method == "POST":
        user_form = UserCreationForm(request.POST)
        perfil_form = PerfilRegisterForm(request.POST, request.FILES)
        if user_form.is_valid() and perfil_form.is_valid():
            user = user_form.save()
            perfil = perfil_form.save(commit=False)
            perfil.user = user
            perfil.save()
            return redirect("panel_admin/perfiles/perfiles_list.html")
    else:
        user_form = UserCreationForm()
        perfil_form = PerfilRegisterForm()
    return render(request, "panel_admin/perfiles/perfiles_form.html", {
        "user_form": user_form,
        "perfil_form": perfil_form,
    })


@login_required
def perfil_update(request, id):
    perfil = get_object_or_404(Perfil, id=id)
    user = perfil.usuario

    if request.method == "POST":
        user_form = UserChangeForm(request.POST, instance=user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            return redirect("perfiles_list")
    else:
        user_form = UserChangeForm(instance=user)
        perfil_form = PerfilForm(instance=perfil)

    return render(request, "panel_admin/perfiles/perfiles_form.html", {
        "user_form": user_form,
        "perfil_form": perfil_form,
    })

@login_required
def perfil_delete(request, id):
    perfil = get_object_or_404(Perfil, id=id)
    perfil.delete()
    return redirect("panel_admin/perfiles/perfiles_list.html")





@login_required
def domicilios_list(request):
    domicilios = Domicilio.objects.select_related("usuario").all()
    return render(request, "panel_admin/domicilios/domicilios_list.html", {"domicilios": domicilios})

@login_required
def domicilio_detail(request, id):
    domicilio = get_object_or_404(Domicilio, id=id)
    return render(request, "panel_admin/domicilios/domicilio_detail.html", {"domicilio": domicilio})

@login_required
def domicilio_create(request):
    if request.method == "POST":
        form = DomicilioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("domicilios_list")
    else:
        form = DomicilioForm()
    return render(request, "panel_admin/domicilios/domicilios_form.html", {"form": form})

@login_required
def domicilio_update(request, id):
    domicilio = get_object_or_404(Domicilio, id=id)
    if request.method == "POST":
        form = DomicilioForm(request.POST, instance=domicilio)
        if form.is_valid():
            form.save()
            return redirect("domicilios_list")
    else:
        form = DomicilioForm(instance=domicilio)
    return render(request, "panel_admin/domicilios/domicilios_form.html", {"form": form})

@login_required
def domicilio_delete(request, id):
    domicilio = get_object_or_404(Domicilio, id=id)
    domicilio.delete()
    return redirect("domicilios_list")





# ------------------------------
# CRUD Pedido / DetallePedido
# ------------------------------
@login_required
def pedidos_list(request):
    pedidos = Pedido.objects.select_related("usuario", "domicilio_envio").all()
    return render(request, "panel_admin/pedidos/pedidos_list.html", {"pedidos": pedidos})

@login_required
def pedido_create(request):
    if request.method == "POST":
        pedido_form = PedidoForm(request.POST)
        formset = DetallePedidoFormSet(request.POST, queryset=DetallePedido.objects.none())

        if pedido_form.is_valid() and formset.is_valid():
            pedido = pedido_form.save(commit=False)

            pedido.carrito = pedido.usuario.carrito

            pedido.total = 0
            pedido.save()

            total = 0
            for form in formset:
                if form.cleaned_data and not form.cleaned_data.get("DELETE", False):
                    detalle = form.save(commit=False, pedido=pedido)
                    detalle.save()
                    total += detalle.subtotal

            pedido.total = total
            pedido.save()

            return redirect("pedidos_list")
    else:
        pedido_form = PedidoForm()
        formset = DetallePedidoFormSet(queryset=DetallePedido.objects.none())

    productos = Producto.objects.all()
    return render(request, "panel_admin/pedidos/pedidos_form.html", {
        "pedido_form": pedido_form,
        "formset": formset,
        "productos": productos,
    })


@login_required
def pedido_update(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    if request.method == "POST":
        form = PedidoForm(request.POST, instance=pedido)
        if form.is_valid():
            form.save()
            return redirect("pedidos_list")
    else:
        form = PedidoForm(instance=pedido)
    return render(request, "panel_admin/pedidos/pedidos_form.html", {"form": form})

@login_required
def pedido_delete(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    pedido.delete()
    return redirect("pedidos_list")

@login_required
def pedido_detail(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    detalles = pedido.detalles.select_related("producto")
    return render(request, "panel_admin/pedidos/pedido_detail.html", {
        "pedido": pedido,
        "detalles": detalles,
    })

@login_required
def detallepedido_create(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id)
    if request.method == "POST":
        form = DetallePedidoForm(request.POST)
        if form.is_valid():
            form.save(pedido=pedido)
            return redirect("pedido_detail", id=pedido.id)
    else:
        form = DetallePedidoForm()
    return render(request, "panel_admin/pedidos/detallepedido_form.html", {"form": form, "pedido": pedido})

@login_required
def detallepedido_update(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    if request.method == "POST":
        form = DetallePedidoForm(request.POST, instance=detalle)
        if form.is_valid():
            form.save(pedido=detalle.pedido)
            return redirect("pedido_detail", id=detalle.pedido.id)
    else:
        form = DetallePedidoForm(instance=detalle)
    return render(request, "panel_admin/pedidos/detallepedido_form.html", {"form": form, "pedido": detalle.pedido})

@login_required
def detallepedido_delete(request, id):
    detalle = get_object_or_404(DetallePedido, id=id)
    pedido_id = detalle.pedido.id
    detalle.delete()
    return redirect("pedido_detail", id=pedido_id)





# -------------------------
# CRUD Carrito / Items / Detalles
# -------------------------
@login_required
def carritos_list(request):
    carritos = Carrito.objects.select_related("usuario").all()
    return render(request, "panel_admin/carritos/carritos_list.html", {"carritos": carritos})

@login_required
def carrito_create(request):
    if request.method == "POST":
        carrito_form = CarritoForm(request.POST)
        formset = ItemCarritoFormSet(request.POST)
        if carrito_form.is_valid() and formset.is_valid():
            carrito = carrito_form.save()
            items = formset.save(commit=False)
            for item in items:
                item.carrito = carrito
                item.save()
            return redirect("carritos_list")
    else:
        carrito_form = CarritoForm()
        formset = ItemCarritoFormSet()
    return render(request, "panel_admin/carritos/carritos_form.html", {
        "carrito_form": carrito_form,
        "formset": formset,
    })


@login_required
def carrito_update(request, id):
    carrito = get_object_or_404(Carrito, id=id)
    if request.method == "POST":
        carrito_form = CarritoForm(request.POST, instance=carrito)
        formset = ItemCarritoFormSet(request.POST, instance=carrito)
        if carrito_form.is_valid() and formset.is_valid():
            carrito_form.save()
            formset.save()
            return redirect("carritos_list")
    else:
        carrito_form = CarritoForm(instance=carrito)
        formset = ItemCarritoFormSet(instance=carrito)
    return render(request, "panel_admin/carritos/carritos_form.html", {
        "carrito_form": carrito_form,
        "formset": formset,
    })

@login_required
def carrito_delete(request, id):
    carrito = get_object_or_404(Carrito, id=id)
    carrito.delete()
    return redirect("carritos_list")

def carrito_detail(request, id):
    carrito = get_object_or_404(Carrito, id=id)
    items = carrito.items.select_related("producto")
    return render(request, "panel_admin/carritos/detail.html", {
        "carrito": carrito,
        "items": items,
    })

@login_required
def items_list(request):
    items = ItemCarrito.objects.all()
    return render(request, "panel_admin/items/items_list.html", {"items": items})

@login_required
def detalles_list(request):
    detalles = DetallePedido.objects.all()
    return render(request, "panel_admin/detalles/detalles_list.html", {"detalles": detalles})





# -------------------------
# CRUD Pagos
# -------------------------
@login_required
def pagos_list(request):
    pagos = Pago.objects.select_related("pedido", "usuario").all()
    return render(request, "panel_admin/pagos/pagos_list.html", {"pagos": pagos})

@login_required
def pago_create(request):
    if request.method == "POST":
        form = PagoCreateForm(request.POST)
        if form.is_valid():
            pago = form.save(commit=False)
            pedido = pago.pedido
            pago.usuario = pedido.usuario
            pago.monto = pedido.total
            pago.save()
            return redirect("pagos_list")
    else:
        form = PagoCreateForm()
    return render(request, "panel_admin/pagos/pagos_form.html", {"form": form})


@login_required
def pago_update(request, id):
    pago = get_object_or_404(Pago, id=id)
    if request.method == "POST":
        form = PagoEditForm(request.POST, instance=pago)
        if form.is_valid():
            form.save()
            return redirect("pagos_list")
    else:
        form = PagoEditForm(instance=pago)
    return render(request, "panel_admin/pagos/pagos_form.html", {"form": form})


@login_required
def pago_delete(request, id):
    pago = get_object_or_404(Pago, id=id)
    pago.delete()
    return redirect("pagos_list")

