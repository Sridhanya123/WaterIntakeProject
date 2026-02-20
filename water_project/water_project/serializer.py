from .models import WaterIntake
from rest_framework import serializers

class WaterSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterIntake
        fields = '__all__'
        read_only_fields = ['user', 'date', 'time']