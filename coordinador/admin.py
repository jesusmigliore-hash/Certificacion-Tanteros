from django.contrib import admin

from .models import Obra, Rubro, Tantero


@admin.register(Rubro)
class RubroAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "activo")
    list_filter = ("activo",)
    search_fields = ("nombre", "descripcion")


@admin.register(Obra)
class ObraAdmin(admin.ModelAdmin):
    list_display = ("id", "codigo", "nombre", "activo")
    list_filter = ("activo",)
    search_fields = ("codigo", "nombre")


@admin.register(Tantero)
class TanteroAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "grupo", "rubro")
    list_filter = ("grupo", "rubro")
    search_fields = ("nombre", "grupo")
