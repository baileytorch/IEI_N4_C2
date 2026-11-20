from django import forms
from . import models as mo

class FormularioBiblioteca(forms.ModelForm):
    class Meta:
        model = mo.Biblioteca
        fields = ['nombre','web','correo','telefono','direccion']
        widgets ={
            'nombre':forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Biblioteca...',
                    'type': 'text'
                }
            ),            
            'web':forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Página Web Biblioteca...',
                    'type': 'text'
                }
            ),
            'correo':forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Correo contacto...',
                    'type': 'email'
                }
            ),
            'telefono':forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Teléfono contacto...',
                    'type': 'text'
                }
            )
        }

class AutorForm(forms.ModelForm):
    class Meta:
        model = mo.Autor
        fields = [
            'nombre',
            'pseudonimo',
            'nacionalidad',
            'fecha_nacimiento',
            'fecha_defuncion',
            'biografia'
        ]
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre Autor...',
                    'type': 'text'
                }
            ),
            'pseudonimo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Pseudónimo Autor...',
                    'type': 'text'
                }
            ),
            'nacionalidad': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'fecha_nacimiento': forms.DateInput(
                format=["%d/%m/%Y"],
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'placeholder': 'DD/MM/YYYY'
                }
            ),
            'fecha_defuncion': forms.DateInput(
                format=["%d/%m/%Y"],
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'placeholder': 'DD/MM/YYYY'
                }
            ),
            'biografia': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['nacionalidad'].empty_label = '-- Selecciona una opción --'

class SubGeneroForm(forms.ModelForm):
    class Meta:
        model = mo.SubGenero
        fields = [
            'subgenero',
            'descripcion',
            'genero'
        ]
        widgets = {
            'subgenero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Género Literario...',
                    'type': 'text'
                }),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                }),
            'genero': forms.Select(
                attrs={
                    'class': 'form-select'
                })
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['genero'].empty_label = '-- Selecciona una opción --'
        
class LibroForm(forms.ModelForm):
    class Meta:
        model = mo.Libro
        fields = [
            'titulo',
            'paginas',
            'autor',
            'subgenero',
            'sinopsis'
        ]
        widgets = {
            'titulo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Título Libro...',
                    'type': 'text'
                }
            ),
            'paginas': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'type': 'number'
                }
            ),
            'autor': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'subgenero': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'sinopsis': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['autor'].empty_label = '-- Selecciona una opción --'
        self.fields['subgenero'].empty_label = '-- Selecciona una opción --'