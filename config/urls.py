"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from paginasinicio import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.v_paginainicio, name = 'paginainicial'),
    path('registro/', views.v_paginaregistro, name = 'paginaregistrar'),
    path('tareas/', views.v_tareas, name = 'tareas'),
    path('tareas/completadas/', views.v_tareascompletadas, name = 'tareascompletadas'),
    path('tareas/crear/', views.v_creartarea, name = 'creartarea'),
    path('tareas/<int:tarea_id>/', views.v_detalletarea, name = 'detalletarea'),
    path('tareas/<int:tarea_id>/completar/', views.v_completartarea, name = 'completartarea'),
    path('tareas/<int:tarea_id>/eliminar/', views.v_eliminartarea, name = 'eliminartarea'),
    path('logout/', views.v_cerrarsesion, name = 'logout'),
    path('login/', views.v_paginalogin, name = 'login')
]
