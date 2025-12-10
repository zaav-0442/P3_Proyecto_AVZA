from django.shortcuts import render

# Create your views here.

def fiestas(request):
    return render(request, "fiestas/fiestas.html")
