from django.db import models


class Rubro(models.Model):
    nombre = models.CharField(max_length=30, unique=True)
    activo = models.BooleanField(default=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = "rubro"
        verbose_name_plural = "rubros"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Obra(models.Model):
    nombre = models.CharField(max_length=30)
    codigo = models.CharField(max_length=50, unique=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "obra"
        verbose_name_plural = "obras"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Tantero(models.Model):
    nombre = models.CharField(max_length=200)
    grupo = models.CharField(max_length=100, blank=True)
    rubro = models.ForeignKey(
        Rubro,
        on_delete=models.CASCADE,
        related_name="tanteros",
        verbose_name="rubro",
    )

    class Meta:
        verbose_name = "tantero"
        verbose_name_plural = "tanteros"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Tarea(models.Model):
    UNIDAD_CHOICES = [
        ("m2", "m2"),
        ("ml", "ml"),
        ("un", "un"),
        ("jornal", "jornal"),
        ("m²", "m²"),
        ("ud", "ud"),
    ]

    TIPO_MEDICION_CHOICES = [
        ("Superficie", "Superficie"),
        ("Superficie Parcial", "Superficie Parcial"),
        ("Lineal", "Lineal"),
        ("Unidad", "Unidad"),
        ("Jornal", "Jornal"),
    ]

    rubro = models.ForeignKey(Rubro, on_delete=models.CASCADE, related_name="tareas", verbose_name="rubro",)
    detalle_visible = models.CharField(max_length=200, verbose_name="detalle visible")
    unidad = models.CharField(max_length=20,choices=UNIDAD_CHOICES,verbose_name="unidad",)
    tipo_medicion = models.CharField(max_length=30,choices=TIPO_MEDICION_CHOICES,verbose_name="tipo de medición",)
    observacion = models.CharField(max_length=500,blank=True,verbose_name="observación",)

    class Meta:
        verbose_name = "tarea"
        verbose_name_plural = "tareas"
        ordering = ["rubro", "detalle_visible"]

    def __str__(self):
        return f"{self.detalle_visible} ({self.rubro})"
