from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.forms import modelformset_factory
from apps.usuarios.models import Domicilio
from apps.pagos.models import Pago
from apps.envios.models import Envio
from apps.productos.models import Producto
from .forms import PedidoForm, DetallePedidoForm
from .models import Carrito, Pedido, DetallePedido, Carrito, ItemCarrito
from decimal import Decimal





def obtener_carrito_session(request):
    session_cart = request.session.get("carrito", {})
    carrito = []

    for prod_id, cantidad in session_cart.items():
        prod = get_object_or_404(Producto, id=prod_id)
        carrito.append({
            "producto": prod,
            "cantidad": cantidad,
            "subtotal": prod.precio * cantidad,
        })

    return carrito


def calcular_totales_session(carrito):
    subtotal = Decimal("0")
    for item in carrito:
        producto = item["producto"]
        cantidad = Decimal(item["cantidad"])
        subtotal += producto.precio * cantidad
    iva = subtotal * Decimal("0.16")
    total = subtotal + iva
    return subtotal, iva, total


def obtener_carrito(request):
    if request.user.is_authenticated:
        carrito, created = Carrito.objects.get_or_create(
            usuario=request.user,
            activo=True
        )
        return carrito

    carrito_sesion = request.session.get('carrito', {})

    return carrito_sesion



def vista_carrito(request):
    es_invitado = not request.user.is_authenticated

    if es_invitado:
        carrito = obtener_carrito_session(request)
        subtotal, iva, total = calcular_totales_session(carrito)
    else:
        carrito = request.user.carrito
        subtotal = carrito.subtotal
        iva = carrito.iva
        total = carrito.total

    return render(request, "compras/carrito.html", {
        "carrito": carrito,
        "subtotal": subtotal,
        "iva": iva,
        "total": total,
        "es_invitado": es_invitado,
    })

def agregar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.user.is_authenticated:
        carrito = obtener_carrito(request)

        item, created = ItemCarrito.objects.get_or_create(
            carrito=carrito,
            producto=producto,
            defaults={'cantidad': 1}
        )

        if not created:
            item.cantidad += 1
            item.save()

    else:
        carrito = request.session.get("carrito", {})

        if str(producto_id) in carrito:
            carrito[str(producto_id)] += 1
        else:
            carrito[str(producto_id)] = 1

        request.session["carrito"] = carrito

    return redirect("carrito")



def disminuir_producto(request, item_id):
    if request.user.is_authenticated:
        item = get_object_or_404(ItemCarrito, id=item_id)

        if item.cantidad > 1:
            item.cantidad -= 1
            item.save()
        else:
            item.delete()
    else:
        carrito = request.session.get("carrito", {})

        if str(item_id) in carrito:
            if carrito[str(item_id)] > 1:
                carrito[str(item_id)] -= 1
            else:
                del carrito[str(item_id)]

        request.session["carrito"] = carrito

    return redirect("carrito")



def eliminar_producto(request, item_id):
    if request.user.is_authenticated:
        item = get_object_or_404(ItemCarrito, id=item_id)
        item.delete()
    else:
        carrito = request.session.get("carrito", {})

        if str(item_id) in carrito:
            del carrito[str(item_id)]

        request.session["carrito"] = carrito

    return redirect("carrito")



@login_required
def checkout(request):
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)

    domicilios = Domicilio.objects.filter(usuario=request.user)

    subtotal = sum(item.subtotal for item in carrito.items.all())
    iva = subtotal * Decimal("0.16")
    total = subtotal + iva

    if request.method == "POST":
        domicilio_id = request.POST.get("direccion_id")
        metodo_pago = request.POST.get("metodo")

        pedido = Pedido.objects.create(
            usuario=request.user,
            carrito=carrito,
            total=total,
            metodo_pago=metodo_pago,
            domicilio_envio_id=domicilio_id,
            estado="PENDIENTE"
        )

        for item in carrito.items.all():
            DetallePedido.objects.create(
                pedido=pedido,
                producto=item.producto,
                cantidad=item.cantidad,
                precio_unitario=item.producto.precio,
                subtotal=item.subtotal
            )

        Pago.objects.create(
            pedido=pedido,
            usuario=request.user,
            monto=total,
            metodo=metodo_pago,
            confirmado=False
        )

        Envio.objects.create(
            pedido=pedido,
            empresa_envio="Por asignar",
            costo_envio=Decimal("0.00"),
        )

        carrito.items.all().delete()
        carrito.activo = True
        carrito.save()

        return redirect("pedido_exitoso", pedido_id=pedido.id)

    ultima_direccion = domicilios.last()
    return render(request, "checkout/checkout.html", {
        "carrito": carrito,
        "domicilios": domicilios,
        "subtotal": subtotal,
        "iva": iva,
        "total": total,
        "ultima_direccion": ultima_direccion,
    })


@login_required
def pedido_exitoso(request, pedido_id):
    pedido = Pedido.objects.get(id=pedido_id, usuario=request.user)
    pago = getattr(pedido, "pago", None)
    return render(request, "checkout/pedido_exitoso.html", {
        "pedido": pedido,
        "pago": pago
    })

DetallePedidoFormSet = modelformset_factory(
    DetallePedido,
    form=DetallePedidoForm,
    extra=1,
    can_delete=True
)