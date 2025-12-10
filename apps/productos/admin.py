from django.contrib import admin
from .models import Producto, Categoria

# Register your models here.
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
admin.site.register(Categoria, CategoriaAdmin)

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'categoria', 'disponible', 'stock')
    list_filter = ('categoria', 'disponible')
    search_fields = ('nombre', 'descripcion')
admin.site.register(Producto, ProductoAdmin)