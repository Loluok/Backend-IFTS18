from django.shortcuts import render, get_object_or_404
from .models import Autor


def autor_lista(request):
    autores = Autor.objects.all().order_by('apellido', 'nombre')
    return render(request, "autor/detalle.html", {"autores": autores})

def autor_detalle(request, pk): # por si quiero presentar uno solito
    autor = get_object_or_404(Autor, pk=pk)
    return render(request, "autor/detalle.html", {"autor": autor})