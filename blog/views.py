from django.shortcuts import render
from django.views.generic import CreateView
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from blog.models import Tanlash, Oqituvchi, Savol, Bu, CustomUser
from blog.serializers import TanlashSerializer, OqituvchiSerializer, SavolSerializer, BuSerializer, CustomUserSerializer


# Create your views here.
class TanlashList(ListAPIView):
    queryset = Tanlash.objects.all()
    serializer_class = TanlashSerializer

class TanlashRetrieve(RetrieveAPIView):
    queryset = Tanlash.objects.all()
    serializer_class = TanlashSerializer

class OqituvchiList(ListAPIView):
    queryset = Oqituvchi.objects.all()
    serializer_class = OqituvchiSerializer

class OqituvchiRetrieve(RetrieveAPIView):
    queryset = Oqituvchi.objects.all()
    serializer_class = OqituvchiSerializer

class SavolList(ListAPIView):
    queryset = Savol.objects.all()
    serializer_class = SavolSerializer

class SavolRetrieve(RetrieveAPIView):
    queryset = Savol.objects.all()
    serializer_class = SavolSerializer

class SavolCreate(CreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Savol.objects.all()
    serializer_class = SavolSerializer

class BuList(ListAPIView):
    queryset = Bu.objects.all()
    serializer_class = BuSerializer

class BuRetrieve(RetrieveAPIView):
    queryset = Bu.objects.all()
    serializer_class = BuSerializer


class CustomUserCreate(CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer

class LoginAPIView(APIView):
    def post(self, request):
        phone_number = request.data.get("phone_number")
        ism = request.data.get("ism")

        try:
            customuser = CustomUser.objects.get(phone_number=phone_number)
        except CustomUser.DoesNotExist:
            return Response({"xato": "Bunday foydalanuvchi topilmadi!"})
        request.session['foydalanuvchi_id'] = customuser.id
        return Response({"xabar": "Tizimga muvaffaqiyatli kirdingiz"})

class LogoutAPIView(APIView):
    def post(self, request):
        if 'customuser_id' in request.session:
            del request.session['customuser_id']
        return Response({"xabar": "Tizimdan chiqildi"})
