from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path,include
from bilbioteca import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.inicio,name='inicio'),
    path('bilbioteca/',include('bilbioteca.urls')),
    
    path('cuentas/', include('django.contrib.auth.urls'), name='cuentas'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('registro/', views.registro, name='registro')
]
