from django import forms

from .models import Obra, Rubro, Tantero, Tarea


class RubroForm(forms.ModelForm):
    class Meta:
        model = Rubro
        fields = ("nombre", "activo", "descripcion")
        labels = {
            "nombre": "Nombre del rubro",
            "activo": "Activo",
            "descripcion": "Descripción",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={
                "placeholder": "Ej. Construcción",
                "class": "campo",
            }),
            "descripcion": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Descripción opcional del rubro",
                "class": "campo",
            }),
            "activo": forms.CheckboxInput(attrs={"class": "casilla"}),
        }


class ObraForm(forms.ModelForm):
    class Meta:
        model = Obra
        fields = ("nombre", "codigo", "activo")
        labels = {
            "nombre": "Nombre de la obra",
            "codigo": "Código de obra",
            "activo": "Activo",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={
                "placeholder": "Ej. Puente Norte",
                "class": "campo",
            }),
            "codigo": forms.TextInput(attrs={
                "placeholder": "Ej. OB-001",
                "class": "campo",
            }),
            "activo": forms.CheckboxInput(attrs={"class": "casilla"}),
        }


class TanteroForm(forms.ModelForm):
    class Meta:
        model = Tantero
        fields = ("nombre", "grupo", "rubro")
        labels = {
            "nombre": "Nombre del tantero",
            "grupo": "Grupo",
            "rubro": "Rubro",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={
                "placeholder": "Ej. Tantero 1",
                "class": "campo",
            }),
            "grupo": forms.TextInput(attrs={
                "placeholder": "Ej. Grupo A",
                "class": "campo",
            }),
            "rubro": forms.Select(attrs={"class": "campo"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["rubro"].queryset = Rubro.objects.filter(activo=True)
        self.fields["rubro"].empty_label = "Seleccione un rubro"


class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ("rubro", "detalle_visible", "unidad", "tipo_medicion", "observacion")
        labels = {
            "rubro": "Rubro",
            "detalle_visible": "Detalle visible",
            "unidad": "Unidad",
            "tipo_medicion": "Tipo de medición",
            "observacion": "Observación",
        }
        widgets = {
            "rubro": forms.Select(attrs={"class": "campo"}),
            "detalle_visible": forms.TextInput(attrs={
                "placeholder": "Ej. Excavación en material tipo I",
                "class": "campo",
            }),
            "unidad": forms.Select(attrs={"class": "campo"}),
            "tipo_medicion": forms.Select(attrs={"class": "campo"}),
            "observacion": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Observación opcional",
                "class": "campo",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["rubro"].queryset = Rubro.objects.filter(activo=True)
        self.fields["rubro"].empty_label = "Seleccione un rubro"
        self.fields["observacion"].required = False
