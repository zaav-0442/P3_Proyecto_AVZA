from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .models import Domicilio, Perfil
from apps.compras.models import Carrito, ItemCarrito
from apps.productos.models import Producto  
from .forms import RegistroForm, LoginForm, PerfilForm, DomicilioForm

# Create your views here.

def registro_view(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistroForm()
    return render(request, "usuarios/registro.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            fusionar_carrito_session(user, request)
            return redirect("inicio")
    else:
        form = LoginForm()
    return render(request, "usuarios/login.html", {"form": form})

def fusionar_carrito_session(user, request):
    session_cart = request.session.get("carrito", {})
    if not session_cart:
        return

    carrito_usuario = Carrito.objects.get(usuario=user, activo=True)

    for prod_id, cantidad in session_cart.items():
        producto = Producto.objects.get(id=prod_id)
        item, created = ItemCarrito.objects.get_or_create(
            carrito=carrito_usuario,
            producto=producto,
            defaults={'cantidad': cantidad}
        )
        if not created:
            item.cantidad += cantidad
        item.save()

    request.session["carrito"] = {}

def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def perfil(request):
    perfil, created = Perfil.objects.get_or_create(usuario=request.user)

    if request.method == "POST":
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            form.save()
            return redirect("perfil")
    else:
        form = PerfilForm(instance=perfil)

    return render(request, "usuarios/perfil.html", {"perfil": perfil})

@login_required
def editar_perfil(request):
    perfil = request.user.perfil
    if request.method == "POST":
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            form.save()
            return redirect("perfil")
    else:
        form = PerfilForm(instance=perfil)
    return render(request, "usuarios/editar_perfil.html", {"form": form})

@login_required
def agregar_domicilio(request):
    if request.method == "POST":
        principal = bool(request.POST.get("principal"))

        if principal:
            Domicilio.objects.filter(usuario=request.user, principal=True).update(principal=False)

        Domicilio.objects.create(
            usuario=request.user,
            direccion=request.POST.get("direccion"),
            ciudad=request.POST.get("ciudad"),
            estado=request.POST.get("estado"),
            codigo_postal=request.POST.get("codigo_postal"),
            principal=principal
        )
        return redirect("checkout")

    return render(request, "usuarios/agregar_domicilio.html")




