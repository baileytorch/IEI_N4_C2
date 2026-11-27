from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from rest_framework.authentication import SessionAuthentication
from django import forms
from rest_framework import viewsets
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView

from . import models as mo
from . import serializer as ser
from . import forms as fo

@login_required
def inicio(request):
    return render(request,'inicio.html')

class PaisViewSet(viewsets.ModelViewSet):
    queryset = mo.Pais.objects.all()
    serializer_class = ser.PaisSerializer

class PaisListView(ListView):
    model = mo.Pais
    template_name = 'biblioteca/paises/lista_paises.html'

class RegionViewSet(viewsets.ModelViewSet):
    queryset = mo.Region.objects.all()
    serializer_class = ser.RegionSerializer

class RegionListView(ListView):
    model = mo.Region
    template_name = 'biblioteca/regiones/lista_regiones.html'

class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset = mo.Provincia.objects.all()
    serializer_class = ser.ProvinciaSerializer

class ComunaViewSet(viewsets.ModelViewSet):
    queryset = mo.Comuna.objects.all()
    serializer_class = ser.ComunaSerializer

class DireccionViewSet(viewsets.ModelViewSet):
    queryset = mo.Direccion.objects.all()
    serializer_class = ser.DireccionSerializer

class BibliotecaListView(ListView):
    model = mo.Biblioteca
    template_name = 'biblioteca/biblioteca/lista_bibliotecas.html'

class CrearBiblioteca(CreateView):
    form_class = fo.FormularioBiblioteca
    model = mo.Biblioteca
    success_url = 'listado_bibliotecas'
    template_name = 'biblioteca/biblioteca/crear_biblioteca.html'

class ListadoCategorias(ListView):
    model = mo.SubGenero
    template_name = 'biblioteca/categoria/lista_categorias.html'

class CrearCategoria(CreateView):
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    success_url = 'listado_categorias'
    template_name = 'biblioteca/categoria/formulario_categoria.html'

class ActualizarCategoria(UpdateView):
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    success_url = reverse_lazy('listado_categorias')
    template_name = 'biblioteca/categoria/formulario_categoria.html'

class AutorListView(ListView):
    model = mo.Autor
    template_name = 'biblioteca/autor/lista_autores.html'
    
class AutorCreateView(CreateView):
    form_class = fo.AutorForm
    model = mo.Autor
    success_url = 'listado_autores'
    template_name = 'biblioteca/autor/crear_autor.html'

class ListadoLibros(ListView):
    model = mo.Libro
    template_name = 'biblioteca/libro/lista_libros.html'
    
class CrearLibro(LoginRequiredMixin,CreateView):
    form_class = fo.LibroForm
    model = mo.Libro
    success_url = 'listado_libros'
    template_name = 'biblioteca/libro/formulario_libro.html'

class ActualizarLibro(LoginRequiredMixin,UpdateView):
    form_class = fo.LibroForm
    model = mo.Libro
    success_url = reverse_lazy('listado_libros')
    template_name = 'biblioteca/libro/formulario_libro.html'

class DetalleLibro(DetailView):
    model = mo.Libro
    template_name = 'biblioteca/libro/detalle_libro.html'
    
class EliminarLibro(LoginRequiredMixin,DeleteView):
    model = mo.Libro
    success_url = reverse_lazy('listado_libros')
    template_name = 'biblioteca/libro/eliminar_libro.html'