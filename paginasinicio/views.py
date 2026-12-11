from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.http import HttpResponse
from .forms import TareaForm
from .models import Tarea
from django.utils import timezone
from django.contrib.auth.decorators import login_required

def v_paginainicio(request):
    return render(request,'paginainicio.html')

def v_paginaregistro(request):
    if request.method == 'GET':
        return render(request,'paginaregistro.html', {'form':UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(
                    username=request.POST['username'], 
                    password=request.POST['password1']
                )
                user.save()
                login(request, user)
                return redirect('tareas')
            except:
                return render(
                    request,
                    "paginaregistro.html",
                    {"form": UserCreationForm, "error": "El nombre de usuario ya existe."}
                )
        return render(
            request,
            "paginaregistro.html",
            {"form": UserCreationForm, "error": "Las contraseñas no coinciden."}
        )

@login_required
def v_tareas(request):
    tareas = Tarea.objects.filter(user=request.user, fechacompletada__isnull=True)
    return render(request, 'tareas.html', {
        'tareas': tareas,
        'tipopagina': 'Tareas pendientes'
    })


@login_required
def v_tareascompletadas(request):
    tareas = Tarea.objects.filter(user=request.user, fechacompletada__isnull=False).order_by('-fechacompletada')
    return render(request, 'tareas.html', {
        'tareas': tareas,
        'tipopagina': 'Tareas completadas'
    })

@login_required
def v_creartarea(request):
    if request.method == 'GET':
        return render(request, 'creartarea.html', {'form': TareaForm})
    else:
        try:
            form = TareaForm(request.POST)
            nueva_tarea = form.save(commit=False)
            nueva_tarea.user = request.user
            nueva_tarea.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'creartarea.html', {
                'form': TareaForm,
                'error': 'Ingrese tipos de datos correctos'
            })


@login_required
def v_detalletarea(request, tarea_id):
    if request.method == 'GET':
        tarea = get_object_or_404(Tarea, pk=tarea_id, user=request.user)
        form = TareaForm(instance=tarea)
        return render(request, 'detalletarea.html', {
            'tarea': tarea,
            'form': form
        })
    else:
        try:
            tarea = get_object_or_404(Tarea, pk=tarea_id, user=request.user)
            form = TareaForm(request.POST, instance=tarea)
            form.save()
            return redirect('tareas')
        except ValueError:
            return render(request, 'detalletarea.html', {
                'tarea': tarea,
                'form': form,
                'error': 'Error al actualizar la tarea'
            })

@login_required
def v_completartarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, user=request.user)
    if request.method == 'POST':
        tarea.fechacompletada = timezone.now()
        tarea.save()
        return redirect('tareas')

@login_required
def v_eliminartarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id, user=request.user)
    if request.method == 'POST':
        tarea.delete()
        return redirect('tareas')

@login_required
def v_cerrarsesion(request):
    logout(request)
    return redirect('paginainicial')

def v_paginalogin(request):
    if request.method == 'GET':
        return render(request, 'paginalogin.html', {'form': AuthenticationForm})
    else:
        user = authenticate(request,
                            username=request.POST['username'],
                            password=request.POST['password'])
        if user is None:
            return render(request, 'paginalogin.html', {
                'form': AuthenticationForm,
                'error': 'Usuario o contraseña incorrectos'
            })
        else:
            login(request, user)
            return redirect('tareas')

