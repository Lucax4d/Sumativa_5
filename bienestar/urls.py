from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ActividadViewset, EstadoAnimoViewset, RutinaBienestarViewset

router = DefaultRouter()
router.register(r'actividad', ActividadViewset)
router.register(r'estado_animo', EstadoAnimoViewset)
router.register(r'rutina_bienestar', RutinaBienestarViewset)

urlpatterns= [
    path('', include(router.urls)),
]