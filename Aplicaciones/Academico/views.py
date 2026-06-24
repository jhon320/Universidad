from django.shortcuts import render, redirect
from .models import Curso
from django.contrib import messages

# Create your views here.
def home(request):
    cursoslistados = Curso.objects.all()
    messages.success(request, '!Curso Listados¡')
    return render(request, "gestionCursos.html", {"cursos": cursoslistados})

def registrarCurso(request):

    codigo = request.POST['txtCodigo']
    nombre = request.POST['txtNombre']
    creditos = request.POST['txtCreditos']

    # Verificar si el código ya existe
    if Curso.objects.filter(codigo=codigo).exists():
        messages.error(
            request,
            f"El curso con código '{codigo}' ya se encuentra registrado."
        )
        return redirect('/')

    Curso.objects.create(
        codigo=codigo,
        nombre=nombre,
        creditos=creditos
    )
    messages.success(request, "Curso registrado correctamente."    )
    return redirect('/')

def edicionCurso(request,codigo):
    curso=Curso.objects.get(codigo=codigo)
    return render(request, 'edicionCurso.html', {"curso":curso})

def editarCurso(request):
    codigo = request.POST['txtCodigo']
    nombre = request.POST['txtNombre']
    creditos = request.POST['txtCreditos']

    curso=Curso.objects.get(codigo=codigo)
    curso.nombre= nombre
    curso.creditos= creditos
    curso.save()
    messages.success(request, '!Curso Actualizado¡')
    return redirect('/')

def eliminacionCurso(request,codigo):
    curso=Curso.objects.get(codigo=codigo)
    curso.delete()
    messages.success(request, '!Curso Eliminado¡')
    return redirect('/')