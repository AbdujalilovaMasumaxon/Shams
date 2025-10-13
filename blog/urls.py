
from django.urls import path

from blog.models import CustomUser
from .views import TanlashList, TanlashRetrieve, OqituvchiList, OqituvchiRetrieve, SavolList, SavolRetrieve, BuList, \
    BuRetrieve, CustomUserCreate,LoginAPIView

urlpatterns = [
    path('tanlash_list/',TanlashList.as_view(),name='tanlash_list'),
    path('tanlash_retrieve/<int:pk>/',TanlashRetrieve.as_view(),name='tanlash_retrieve'),
    path('oqituvchi_list/',OqituvchiList.as_view(),name='oqituvchi_list'),
    path('oqituvchi_retrieve/<int:pk>/',OqituvchiRetrieve.as_view(),name='oqituvchi_retrieve'),
    path('savol_list/',SavolList.as_view(),name='savol_list'),
    path('savol_retrieve/<int:pk>/',SavolRetrieve.as_view(),name='savol_retrieve'),
    path('bu_list/',BuList.as_view(),name='bu_list'),
    path('bu_retrieve/<int:pk>/',BuRetrieve.as_view(),name='bu_retrieve'),
    path('signup/',CustomUserCreate.as_view(),name='signup'),
    path('login/',LoginAPIView.as_view(),name='login'),


]