from django.urls import path

from . import views

urlpatterns = [
    path("bienvenida/", views.bienvenida, name="bienvenida"),
    path("rubros/", views.rubros, name="rubros"),
    path("obras/", views.obras, name="obras"),
    path("tanteros/", views.tanteros, name="tanteros"),
]
