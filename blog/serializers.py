from rest_framework.serializers import ModelSerializer
from .models import *

class TanlashSerializer(ModelSerializer):
    class Meta:
        model = Tanlash
        fields = '__all__'

class OqituvchiSerializer(ModelSerializer):
    class Meta:
        model = Oqituvchi
        fields = '__all__'

class SavolSerializer(ModelSerializer):
    class Meta:
        model = Savol
        fields = '__all__'

class BuSerializer(ModelSerializer):
    class Meta:
        model = Bu
        fields = '__all__'

class CustomUserSerializer(ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['ism', 'phone_number']


