from django.urls import path, include
from rest_framework import routers
from bilbioteca import views

enrutador = routers.DefaultRouter()

enrutador.register(r'paisesVS', views.PaisViewSet)
enrutador.register(r'regionesVS', views.RegionViewSet)
enrutador.register(r'provinciasVS', views.ProvinciaViewSet)
enrutador.register(r'comunasVS', views.ComunaViewSet)
enrutador.register(r'direccionesVS', views.DireccionViewSet)

urlpatterns = [
    path('', include(enrutador.urls)),
    path('regiones/listado_regiones', views.RegionListView.as_view()),
    path('paises/listado_paises', views.PaisListView.as_view()),
    path('bibliotecas/listado_bibliotecas', views.BibliotecaListView.as_view(), name='listado_bibliotecas'),
    path('bibliotecas/crear_biblioteca', views.CrearBiblioteca.as_view(), name='crear_biblioteca'),
    path('autores/listado_autores', views.AutorListView.as_view(), name='listado_autores'),
    path('autores/crear_autor', views.AutorCreateView.as_view(), name='crear_autor'),
    
    path('categorias/listado_categorias', views.ListadoCategorias.as_view(), name='listado_categorias'),
    path('categorias/crear_categoria', views.CrearCategoria.as_view(), name='crear_categoria'),
    path('categorias/<int:pk>/actualizar_categoria', views.ActualizarCategoria.as_view(), name='actualizar_categoria'),
    path('categorias/<int:pk>/detalle_categoria', views.DetalleLibro.as_view(), name='detalle_categoria'),
    path('categorias/<int:pk>/eliminar_categoria', views.EliminarLibro.as_view(), name='eliminar_categoria')
    ,
    path('libros/listado_libros', views.ListadoLibros.as_view(), name='listado_libros'),
    path('libros/crear_libro', views.CrearLibro.as_view(), name='crear_libro'),
    path('libros/<int:pk>/actualizar_libro', views.ActualizarLibro.as_view(), name='actualizar_libro'),
    path('libros/<int:pk>/detalle_libro', views.DetalleLibro.as_view(), name='detalle_libro'),
    path('libros/<int:pk>/eliminar_libro', views.EliminarLibro.as_view(), name='eliminar_libro')
]