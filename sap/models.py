from django.db import models

class Curso(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Curso")
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"

class Profesor(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Nombre")
    apellido = models.CharField(max_length=50, verbose_name="Apellido")
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad")

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Estudiante(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Nombre")
    apellido = models.CharField(max_length=50, verbose_name="Apellido")
    email = models.EmailField(unique=True, verbose_name="Correo Electrónico")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    # Relación de uno a muchos: Un estudiante pertenece a un curso
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name="estudiantes", verbose_name="Curso Inscrito")

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Asignatura(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Asignatura")
    creditos = models.PositiveIntegerField(verbose_name="Créditos")
    # Relaciones foráneas
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name="asignaturas", verbose_name="Curso")
    profesor = models.ForeignKey(Profesor, on_delete=models.SET_NULL, null=True, blank=True, related_name="asignaturas", verbose_name="Profesor")

    def __str__(self):
        return self.nombre