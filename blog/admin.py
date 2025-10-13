from django.contrib import admin

from .models import Tanlash, Oqituvchi, Savol, Bu, CustomUser

# Register your models here.
admin.site.register(Tanlash)
admin.site.register(Oqituvchi)
admin.site.register(Savol)
admin.site.register(Bu)
admin.site.register(CustomUser)