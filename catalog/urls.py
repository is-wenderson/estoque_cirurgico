# catalog/urls.py

from django.urls import path
from . import views
from .views import InstrumentalCreateView, InstrumentalUpdateView, InstrumentalDeleteView

urlpatterns = [
    path('', views.lista_instrumentais, name='lista_instrumentais'),
    
    path('add/', InstrumentalCreateView.as_view(), name='instrumental_add'), 
    path('edit/<int:pk>/', InstrumentalUpdateView.as_view(), name='instrumental_edit'),
    path('delete/<int:pk>/', InstrumentalDeleteView.as_view(), name='instrumental_delete'),
    
    # Rota para ajuste rápido de estoque
    path('ajustar/<int:pk>/<str:acao>/', views.ajustar_estoque, name='ajustar_estoque'), 
]