from django.urls import path
from . import views

urlpatterns = [
    # /game/ => halaman index
    path('', views.portal,),
    path('moba/', views.moba),
    path('genshin/', views.genshinimpact),
]