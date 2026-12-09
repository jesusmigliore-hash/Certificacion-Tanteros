from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render

from .forms import ObraForm, RubroForm, TanteroForm
from .models import Obra, Rubro, Tantero


def bienvenida(request):
    """Devuelve un mensaje de bienvenida como respuesta HTTP en texto plano."""
    return HttpResponse("Bienvenido a la aplicacion coordinador", content_type="text/plain")


def rubros(request):
    """Alta y listado de rubros."""
    if request.method == "POST":
        form = RubroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Rubro registrado correctamente.")
            return redirect("rubros")
        messages.error(request, "No se pudo guardar. Revisa los campos marcados.")
    else:
        form = RubroForm()

    return render(request, "coordinador/rubros.html", {
        "titulo": "Rubros",
        "descripcion": "Registro y listado de rubros.",
        "form": form,
        "registros": Rubro.objects.all(),
    })


def obras(request):
    """Alta y listado de obras."""
    if request.method == "POST":
        form = ObraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Obra registrada correctamente.")
            return redirect("obras")
        messages.error(request, "No se pudo guardar. Revisa los campos marcados.")
    else:
        form = ObraForm()

    return render(request, "coordinador/obras.html", {
        "titulo": "Obras",
        "descripcion": "Registro y listado de obras.",
        "form": form,
        "registros": Obra.objects.all(),
    })


def tanteros(request):
    """Alta y listado de tanteros."""
    if request.method == "POST":
        form = TanteroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Tantero registrado correctamente.")
            return redirect("tanteros")
        messages.error(request, "No se pudo guardar. Revisa los campos marcados.")
    else:
        form = TanteroForm()

    return render(request, "coordinador/tanteros.html", {
        "titulo": "Tanteros",
        "descripcion": "Registro y listado de tanteros.",
        "form": form,
        "registros": Tantero.objects.select_related("rubro").all(),
    })
