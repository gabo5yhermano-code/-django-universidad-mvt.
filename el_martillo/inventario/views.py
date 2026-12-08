from django.shortcuts import render

# Create your views here.
from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Producto, Cliente
from .forms import ProductoForm, ClienteForm

# CATÁLOGO PÚBLICO + BUSCADOR + PAGINACIÓN
class CatalogoListView(ListView):
    model = Producto
    template_name = 'inventario/catalogo.html'
    context_object_name = 'productos'
    paginate_by = 6
    ordering = ['nombre']

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q) |
                Q(codigo_barras__icontains=q) |
                Q(categoria__nombre__icontains=q)
            )
        return queryset

# CREAR PRODUCTO (Protegido + Alerta Verde)
class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('catalogo')
    success_message = "¡Producto %(nombre)s registrado correctamente!"

# EDITAR PRODUCTO (Protegido + Alerta Azul)
class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/producto_form.html'
    success_url = reverse_lazy('catalogo')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.info(self.request, f"¡Precios/Stock de {self.object.nombre} actualizados!")
        return response

# ELIMINAR PRODUCTO (Protegido + Alerta Amarilla)
class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'inventario/producto_confirm_delete.html'
    success_url = reverse_lazy('catalogo')

    def form_valid(self, form):
        nombre_producto = self.object.nombre
        response = super().form_valid(form)
        messages.warning(self.request, f"El producto {nombre_producto} fue retirado del inventario.")
        return response

# GESTIÓN DE CLIENTES (Protegido)
class ClienteListView(LoginRequiredMixin, ListView):
    model = Cliente
    template_name = 'inventario/clientes.html'
    context_object_name = 'clientes'

class ClienteCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'inventario/cliente_form.html'
    success_url = reverse_lazy('clientes')
    success_message = "Cliente registrado correctamente."
