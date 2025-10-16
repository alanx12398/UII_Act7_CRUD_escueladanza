from django.shortcuts import render, redirect, get_object_or_404
from .models import Alumno

# Listar alumnos
def index(request):
    alumnos = Alumno.objects.all()
    return render(request, 'listar_alumnos.html', {'alumnos': alumnos})

# Ver alumno (opcional, puedes usarlo si quieres detalle)
def ver_alumno(request, id): # <-- Recibe 'id' como argumento
    alumno = get_object_or_404(Alumno, id=id) # <-- Busca el alumno por ID
    return render(request, 'ver_alumno.html', {'alumno': alumno})
# Agregar alumno
def agregar_alumno(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        correo = request.POST['correo']
        Alumno.objects.create(nombre=nombre, correo=correo)
        return redirect('inicio')
    return render(request, 'agregar_alumno.html')

# Editar alumno
def editar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    if request.method == 'POST':
        alumno.nombre = request.POST['nombre']
        alumno.correo = request.POST['correo']
        alumno.save()
        return redirect('inicio')
    return render(request, 'editar_alumno.html', {'alumno': alumno})

# Borrar alumno
def borrar_alumno(request, id):
    alumno = get_object_or_404(Alumno, id=id)
    if request.method == 'POST':
        alumno.delete()
        return redirect('inicio')
    return render(request, 'borrar_alumno.html', {'alumno': alumno})