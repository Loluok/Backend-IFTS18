from django.urls import path
from .views import autor_lista, autor_detalle

urlpatterns = [
    path("", autor_lista, name="autor_lista"),    
    path("<int:pk>/", autor_detalle, name="autor_detalle"),  
]