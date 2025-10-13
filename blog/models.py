from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CharField


class Tanlash(models.Model):
    img = models.ImageField(upload_to='tanlash/')
    title = models.TextField()
    bio = models.TextField()

    def __str__(self):
        return self.title


class Savol(models.Model):
    foydalanuvchi = models.ForeignKey('CustomUser', on_delete=models.CASCADE, related_name="savollar")
    savol = models.TextField()
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.savol[:50]


class Bu(models.Model):
    name = models.CharField(max_length=25)
    img = models.ImageField(upload_to='bu/')

    def __str__(self):
        return self.name


class Oqituvchi(models.Model):
    name = models.CharField(max_length=100)
    rasm = models.ImageField(upload_to="oqituvchi_rasmlar/")

    def __str__(self):
        return self.name


class CustomUser(models.Model):
    ism = models.CharField(max_length=25)
    phone_number = CharField(max_length=13)


    def __str__(self):
        return self.ism



