from django.shortcuts import render

# Create your views here.

def instalaciones(request):
    return render(request, "instalaciones/instalaciones.html")
