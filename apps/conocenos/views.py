from django.shortcuts import render

# Create your views here.

def conocenos(request):
    return render(request, "conocenos/conocenos.html")