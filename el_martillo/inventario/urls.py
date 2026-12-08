from django.urls import path
from . import views

urlpatterns = [
    path('', views.CatalogoListView.as_view(), name='catalogo'),
    path('inventario/nuevo/', views.ProductoCreateView.as_view(), name='producto_nuevo'),
    path('inventario/editar/<int:pk>/', views.ProductoUpdateView.as_view(), name='producto_editar'),
    path('inventario/eliminar/<int:pk>/', views.ProductoDeleteView.as_view(), name='producto_eliminar'),
    path('clientes/', views.ClienteListView.as_view(), name='clientes'),
    path('clientes/nuevo/', views.ClienteCreateView.as_view(), name='cliente_nuevo'),
]
