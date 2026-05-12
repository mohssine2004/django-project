from django.urls import path
from . import views

urlpatterns = [
    path('produits/', views.produit_list),
    path('produits/<int:pk>/', views.produit_detail),
]