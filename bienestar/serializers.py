from rest_framework import serializers
from .models import Actividad, EstadoAnimo, RutinaBienestar

class ActividadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actividad
        fields = '__all__'

class EstadoAnimoSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstadoAnimo
        fields = '__all__'

class RutinaBienestarReadSerializer(serializers.ModelSerializer):
    actividad = ActividadSerializer(read_only=True)
    estado_de_animo = EstadoAnimoSerializer(read_only=True)

    class Meta:
        model = RutinaBienestar
        fields = '__all__'

class RutinaBienestarWriteSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = RutinaBienestar
        fields = '__all__'