from django import forms
from .models import Curso

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'codigo', 'profesor', 'estudiantes']
        labels = {
            'nombre': 'Nombre del Curso',
            'codigo': 'Código Único',
            'profesor': 'Profesor Asignado (ForeignKey)',
            'estudiantes': 'Estudiantes Inscritos (ManyToManyField)',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Programación Python'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. PY101'}),
            'profesor': forms.Select(attrs={'class': 'form-select'}),
            'estudiantes': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
        }


from django import forms
from .models import Curso

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['codigo', 'nombre',] # Asegúrate de incluir 'codigo'

    def clean_codigo(self):
        # 1. Obtener el valor ingresado por el usuario
        codigo = self.cleaned_data.get('codigo')

        # 2. Validar que tenga una longitud mínima de 4 caracteres
        if codigo and len(codigo) < 4:
            raise forms.ValidationError("El código debe tener una longitud mínima de 4 caracteres.")

        # 3. Retornar el texto convertido en mayúsculas
        return codigo.upper() if codigo else codigo

from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'email', 'matricula']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'matricula': forms.TextInput(attrs={'class': 'form-control'}),
        }
