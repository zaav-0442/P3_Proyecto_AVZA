from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto, Categoria

# Create your views here.

def tienda(request):
    categorias = Categoria.objects.all()
    productos = Producto.objects.filter(disponible=True)

    query = request.GET.get("q")
    if query:
        productos = productos.filter(
            Q(nombre__icontains=query) | Q(descripcion__icontains=query)
        )

    categoria_id = request.GET.get("categoria")
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)

    orden = request.GET.get("orden")
    if orden in ["nombre", "precio", "stock"]:
        productos = productos.order_by(orden)

    context = {
        "productos": productos,
        "categorias": categorias,
        "query": query or "",
        "categoria_id": int(categoria_id) if categoria_id else None,
        "orden": orden or "",
    }
    return render(request, "tienda/tienda.html", context)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, "tienda/detalle_producto.html", {"producto": producto})

def categorias(request):
    categorias = Categoria.objects.all()
    return render(request, "tienda/categorias.html", {"categorias": categorias})
