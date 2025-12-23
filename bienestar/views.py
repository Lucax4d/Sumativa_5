from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Actividad, EstadoAnimo, RutinaBienestar
from .serializers import (
    ActividadSerializer,
    EstadoAnimoSerializer,
    RutinaBienestarReadSerializer,
    RutinaBienestarWriteSerializer,
    )

class ActividadViewset(viewsets.ModelViewSet):
    queryset = Actividad.objects.all()
    # permission_classes = [IsAutenticated]

class EstadoAnimoViewset(viewsets.ModelViewSet):
    queryset = EstadoAnimo.objects.all()
    # permission_classes = [IsAutenticated]

class RutinaBienestarViewset(viewsets.ModelViewSet):
    queryset = RutinaBienestar.objects.all()
    # permission_classes = [IsAutenticated]

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return RutinaBienestarReadSerializer
        return RutinaBienestarWriteSerializer
    
