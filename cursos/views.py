from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Curso
from .serializers import CursoSerializer

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    
    # Permite lectura pública (GET), pero exige token para POST, PUT, DELETE
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

from django.shortcuts import render, get_object_or_404
from .models import Curso, Profesor

# 1. Vista para listar todos los cursos
def lista_cursos(request):
    cursos = Curso.objects.all()
    context = {
        'cursos': cursos,
        'total_cursos': cursos.count()
    }
    return render(request, 'cursos/lista.html', context)


# 2. Vista para ver el detalle de un curso específico
def detalle_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    context = {
        'curso': curso,
        'estudiantes': curso.estudiantes.all()
    }
    return render(request, 'cursos/detalle.html', context)

#vistas de procesamiento
from django.shortcuts import render, redirect, get_object_or_404
from .models import Curso
from .forms import CursoForm

# 1. Vista para CREAR un Curso (Manejo de GET y POST)
def crear_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            # Guarda automáticamente el curso y sus relaciones (FK y M2M)
            form.save()
            return redirect('web_lista_cursos')
    else:
        # Petición GET: Muestra el formulario vacío
        form = CursoForm()
    
    context = {'form': form, 'titulo': 'Crear Nuevo Curso'}
    return render(request, 'cursos/formulario.html', context)


# 2. Vista para EDITAR un Curso existente
def editar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    
    if request.method == 'POST':
        # Pasamos instance=curso para que actualice en lugar de crear uno nuevo
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            return redirect('web_lista_cursos')
    else:
        # Petición GET: Muestra el formulario precargado con la información existente
        form = CursoForm(instance=curso)
    
    context = {'form': form, 'titulo': f'Editar Curso: {curso.nombre}'}
    return render(request, 'cursos/formulario.html', context)

from django.shortcuts import render, get_object_or_404
from .models import Profesor # Asegúrate de importar tu modelo Profesor

def detalle_profesor(request, pk):
    # Busca al profesor o devuelve un error 404 si no existe
    profesor = get_object_or_404(Profesor, pk=pk)
    
    return render(request, 'profesor_detalles.html', {'profesor': profesor})

from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Curso
from .forms import CursoForm

# 1. LISTAR CURSOS (Reemplaza a lista_cursos FBV)
class CursoListView(ListView):
    model = Curso
    template_name = 'cursos/lista.html'
    context_object_name = 'cursos'

# 2. DETALLE DE CURSO (Reemplaza a detalle_curso FBV)
class CursoDetailView(DetailView):
    model = Curso
    template_name = 'cursos/detalle.html'
    context_object_name = 'curso'

# 3. CREAR CURSO (Reemplaza a crear_curso FBV)
class CursoCreateView(CreateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Crear Nuevo Curso (CBV)'
        return context

# 4. EDITAR CURSO (Reemplaza a editar_curso FBV)
class CursoUpdateView(UpdateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Curso: {self.object.nombre}'
        return context

# 5. ELIMINAR CURSO (Nueva funcionalidad CRUD)
class CursoDeleteView(DeleteView):
    model = Curso
    template_name = 'cursos/curso_confirm_delete.html'
    success_url = reverse_lazy('web_lista_cursos')
    context_object_name = 'curso'

from django.views.generic import DetailView
from .models import Profesor

class ProfesorDetailView(DetailView):
    model = Profesor
    template_name = 'profesor_detalle.html'
  

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Curso, Profesor
from .forms import CursoForm

# 1. VISTAS PÚBLICAS (Accesibles sin iniciar sesión)
class CursoListView(ListView):
    model = Curso
    template_name = 'cursos/lista.html'
    context_object_name = 'cursos'

class CursoDetailView(DetailView):
    model = Curso
    template_name = 'cursos/detalle.html'
    context_object_name = 'curso'


# 2. VISTAS PROTEGIDAS (Requieren usuario autenticado)
class CursoCreateView(LoginRequiredMixin, CreateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Crear Nuevo Curso (Protegido)'
        return context


class CursoUpdateView(LoginRequiredMixin, UpdateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Curso: {self.object.nombre}'
        return context


class CursoDeleteView(LoginRequiredMixin, DeleteView):
    model = Curso
    template_name = 'cursos/curso_confirm_delete.html'
    success_url = reverse_lazy('web_lista_cursos')
    context_object_name = 'curso'

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def crear_curso(request):
    # Tu lógica para crear el curso aquí
    return render(request, 'web/crear_curso.html')

from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Curso
from .forms import CursoForm

# 1. LISTA DE CURSOS CON PAGINACIÓN
class CursoListView(ListView):
    model = Curso
    template_name = 'cursos/lista.html'
    context_object_name = 'cursos'
    paginate_by = 6  # Muestra máximo 6 cursos por página

class CursoDetailView(DetailView):
    model = Curso
    template_name = 'cursos/detalle.html'
    context_object_name = 'curso'

# 2. CREACIÓN CON MENSAJE FLASH
class CursoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')
    success_message = "¡El curso '%(nombre)s' fue creado exitosamente!"

# 3. EDICIÓN CON MENSAJE FLASH
class CursoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Curso
    form_class = CursoForm
    template_name = 'cursos/formulario.html'
    success_url = reverse_lazy('web_lista_cursos')
    success_message = "¡El curso '%(nombre)s' fue actualizado correctamente!"

# 4. ELIMINACIÓN CON MENSAJE FLASH
class CursoDeleteView(LoginRequiredMixin, DeleteView):
    model = Curso
    template_name = 'cursos/curso_confirm_delete.html'
    success_url = reverse_lazy('web_lista_cursos')
    context_object_name = 'curso'

    def delete(self, request, *args, **kwargs):
        curso = self.get_object()
        messages.warning(self.request, f"El curso '{curso.nombre}' fue eliminado del sistema.")
        return super().delete(request, *args, **kwargs)


from django.views.generic import ListView
from .models import Profesor

class ProfesorListView(ListView):
    model = Profesor
    template_name = 'profesores_lista.html'
    context_object_name = 'profesores'
    paginate_by = 3  # Muestra 3 profesores por página

from django.contrib import messages
from django.contrib.auth.views import LoginView

class CustomLoginView(LoginView):
    template_name = 'login.html'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.info(self.request, f"¡Bienvenido de nuevo, {self.request.user.username}!")
        return response

from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from .models import Estudiante
from .forms import EstudianteForm

# 1. LISTA DE ESTUDIANTES (Paginada)
class EstudianteListView(ListView):
    model = Estudiante
    template_name = 'cursos/estudiantes_lista.html'
    context_object_name = 'estudiantes'
    paginate_by = 5

# 2. DETALLE DE ESTUDIANTE
class EstudianteDetailView(DetailView):
    model = Estudiante
    template_name = 'cursos/estudiante_detalle.html'
    context_object_name = 'estudiante'

# 3. CREAR ESTUDIANTE (Protegido + Mensaje Flash)
class EstudianteCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Estudiante
    form_class = EstudianteForm
    template_name = 'cursos/estudiante_formulario.html'
    success_url = reverse_lazy('web_lista_estudiantes')
    success_message = "¡El estudiante '%(nombre)s %(apellido)s' fue registrado con éxito!"

# 4. EDITAR ESTUDIANTE
class EstudianteUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Estudiante
    form_class = EstudianteForm
    template_name = 'cursos/estudiante_formulario.html'
    success_url = reverse_lazy('web_lista_estudiantes')
    success_message = "¡Los datos del estudiante '%(nombre)s' fueron actualizados correctamente!"

# 5. ELIMINAR ESTUDIANTE
class EstudianteDeleteView(LoginRequiredMixin, DeleteView):
    model = Estudiante
    template_name = 'cursos/estudiante_confirm_delete.html'
    success_url = reverse_lazy('web_lista_estudiantes')
    context_object_name = 'estudiante'

    def delete(self, request, *args, **kwargs):
        estudiante = self.get_object()
        messages.warning(self.request, f"El estudiante '{estudiante.nombre} {estudiante.apellido}' fue eliminado.")
        return super().delete(request, *args, **kwargs)


from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Estudiante, Curso

def inscribir_curso(request, estudiante_id):
    if request.method == 'POST':
        estudiante = get_object_or_404(Estudiante, id=estudiante_id)
        curso_id = request.POST.get('curso_id')
        curso = get_object_or_404(Curso, id=curso_id)
        
        # Vincula la relación N:M
        estudiante.cursos.add(curso)
        
        # Genera la alerta flash
        messages.success(request, f'Estudiante inscrito correctamente en {curso.nombre}.')
        
    return redirect('estudiante_detalle', estudiante_id=estudiante_id)

from django.db.models import Q
from django.views.generic import ListView
from .models import Curso

class CursoListView(ListView):
    model = Curso
    template_name = 'cursos/lista.html'
    context_object_name = 'cursos'
    paginate_by = 6  # Muestra 6 registros por página

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')  # Captura el parámetro ?q= de la URL

        if query:
            # Filtra en el nombre del curso OR en el código OR en el nombre del profesor
            queryset = queryset.filter(
                Q(nombre__icontains=query) | 
                Q(codigo__icontains=query) | 
                Q(profesor__nombre__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Envía el término buscado a la plantilla para conservar el texto en el input
        context['query'] = self.request.GET.get('q', '')
        return context


from django.db.models import Q
from django.views.generic import ListView
from .models import Estudiante


class EstudianteListView(ListView):
    model = Estudiante
    template_name = 'estudiantes/estudiante_list.html'
    context_object_name = 'estudiantes'

    def get_queryset(self):
        # 1. Obtenemos la lista completa original de estudiantes
        queryset = super().get_queryset()

        # 2. Capturamos el texto escrito por el usuario en la URL (?q=...)
        query = self.request.GET.get('q')

        # 3. Si el usuario escribió algo, aplicamos el filtro múltiple
        if query:
            queryset = queryset.filter(
                Q(nombre__icontains=query)
                | Q(apellido__icontains=query)
                | Q(matricula__icontains=query)
            )

        # 4. Devolvemos la lista (filtrada o completa)
        return queryset

