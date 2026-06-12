from django.shortcuts import render, redirect, get_object_or_404
from .models import Estudiante, Curso
from .forms import EstudianteForm, CursoForm

# --- VISTA PRINCIPAL (DASHBOARD) ---
def index(request):
    cursos = Curso.objects.all()
    estudiantes = Estudiante.objects.all()
    
    # Estructura de control: Uso de condicionales y bucles para métricas básicas
    alertas_cursos_vacios = []
    for curso in cursos:
        # Contamos cuántos estudiantes pertenecen a este curso
        conteo_estudiantes = curso.estudiantes.count()
        if conteo_estudiantes == 0:
            alertas_cursos_vacios.append(f"El curso {curso.nombre} no tiene alumnos inscritos.")

    context = {
        'cursos': cursos,
        'estudiantes': estudiantes,
        'alertas_cursos_vacios': alertas_cursos_vacios,
        'total_estudiantes': len(estudiantes),
    }
    return render(request, 'index.html', context)


# --- CRUD DE ESTUDIANTES ---

def listar_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'estudiantes/listar.html', {'estudiantes': estudiantes})

def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'estudiantes/form.html', {'form': form, 'titulo': 'Registrar Estudiante'})

def editar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('listar_estudiantes')
    else:
        form = EstudianteForm(instance=estudiante)
    return render(request, 'estudiantes/form.html', {'form': form, 'titulo': 'Editar Estudiante'})

def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        estudiante.delete()
        return redirect('listar_estudiantes')
    return render(request, 'estudiantes/confirmar_eliminar.html', {'objeto': estudiante, 'tipo': 'Estudiante'})


# --- CRUD DE CURSOS ---

def listar_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'cursos/listar.html', {'cursos': cursos})

def crear_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_cursos')
    else:
        form = CursoForm()
    return render(request, 'cursos/form.html', {'form': form, 'titulo': 'Crear Curso'})

def editar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            return redirect('listar_cursos')
    else:
        form = CursoForm(instance=curso)
    return render(request, 'cursos/form.html', {'form': form, 'titulo': 'Editar Curso'})

def eliminar_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    if request.method == 'POST':
        curso.delete()
        return redirect('listar_cursos')
    return render(request, 'cursos/confirmar_eliminar.html', {'objeto': curso, 'tipo': 'Curso'})