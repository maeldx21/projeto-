from django.urls import path
from . import views

urlpatterns = [
    path('tecnologia/', views.produtos_tecnologia, name='produtos_tecnologia'),
    path('vestuario/', views.produtos_vestuario, name='produtos_vestuario'),
    path('produto/<int:pk>/', views.produto_detalhe, name='produto_detalhe'),
]
