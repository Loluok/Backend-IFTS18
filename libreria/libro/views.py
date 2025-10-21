from django.shortcuts import render
from .models import Libro

def lista_libros(request):
    libros = Libro.objects.all().order_by('titulo')
    return render(request, "libro/lista.html", {"libros": libros})