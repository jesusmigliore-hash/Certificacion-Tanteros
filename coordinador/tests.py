from django.contrib import admin
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import Obra, Rubro, Tantero


class BienvenidaTests(TestCase):

    def test_bienvenida_devuelve_mensaje(self):
        url = reverse('bienvenida')
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'text/plain')
        self.assertIn('Bienvenido', response.content.decode())

    def test_bienvenida_url_directa(self):
        response = self.client.get('/bienvenida/')

        self.assertEqual(response.status_code, 200)


class RubroTests(TestCase):

    def test_creacion_y_str(self):
        rubro = Rubro.objects.create(nombre="Construccion")

        self.assertTrue(rubro.activo)
        self.assertEqual(rubro.descripcion, "")
        self.assertEqual(str(rubro), "Construccion")
        self.assertEqual(Rubro.objects.count(), 1)

    def test_nombre_duplicado_falla(self):
        Rubro.objects.create(nombre="Construccion")

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Rubro.objects.create(nombre="Construccion")


class ObraTests(TestCase):

    def test_creacion_y_str(self):
        obra = Obra.objects.create(nombre="Puente Norte", codigo="OB-001")

        self.assertTrue(obra.activo)
        self.assertEqual(str(obra), "OB-001 - Puente Norte")

    def test_codigo_duplicado_falla(self):
        Obra.objects.create(nombre="Puente Norte", codigo="OB-001")

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Obra.objects.create(nombre="Otra obra", codigo="OB-001")

    def test_puede_desactivarse(self):
        obra = Obra.objects.create(nombre="Escuela", codigo="OB-002", activo=False)

        self.assertFalse(obra.activo)


class TanteroTests(TestCase):

    def setUp(self):
        self.rubro = Rubro.objects.create(nombre="Agregados")

    def test_creacion_y_str(self):
        tantero = Tantero.objects.create(nombre="Tantero 1", grupo="Grupo A",
                                          rubro=self.rubro)

        self.assertEqual(str(tantero), "Tantero 1")
        self.assertEqual(tantero.rubro_id, self.rubro.id)

    def test_relacion_inversa(self):
        Tantero.objects.create(nombre="Tantero 1", rubro=self.rubro)
        Tantero.objects.create(nombre="Tantero 2", rubro=self.rubro)

        self.assertEqual(self.rubro.tanteros.count(), 2)

    def test_grupo_puede_estar_vacio(self):
        tantero = Tantero.objects.create(nombre="Tantero 3", rubro=self.rubro)

        self.assertEqual(tantero.grupo, "")

    def test_rubro_es_obligatorio(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Tantero.objects.create(nombre="Sin rubro")


class AdminRegistrationTests(TestCase):

    def test_modelos_registrados(self):
        self.assertIn(Rubro, admin.site._registry)
        self.assertIn(Obra, admin.site._registry)
        self.assertIn(Tantero, admin.site._registry)


class VistasFormularioTests(TestCase):

    def test_paginas_devuelven_200_y_usan_base(self):
        for nombre_url in ("rubros", "obras", "tanteros"):
            with self.subTest(url=nombre_url):
                response = self.client.get(reverse(nombre_url))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "coordinador/base.html")

    def test_alta_de_rubro_valida(self):
        response = self.client.post(reverse("rubros"), {
            "nombre": "Electricidad",
            "activo": "on",
            "descripcion": "Instalaciones eléctricas",
        })

        self.assertRedirects(response, reverse("rubros"))
        self.assertEqual(Rubro.objects.count(), 1)
        self.assertTrue(Rubro.objects.get(nombre="Electricidad").activo)

    def test_alta_de_rubro_invalida_no_guarda(self):
        response = self.client.post(reverse("rubros"), {"nombre": ""})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Rubro.objects.count(), 0)
        self.assertFalse(response.context["form"].is_valid())
        self.assertIn("nombre", response.context["form"].errors)

    def test_alta_de_obra_valida(self):
        response = self.client.post(reverse("obras"), {
            "nombre": "Escuela Central",
            "codigo": "OB-100",
            "activo": "on",
        })

        self.assertRedirects(response, reverse("obras"))
        self.assertEqual(Obra.objects.count(), 1)

    def test_alta_de_tantero_valida(self):
        rubro = Rubro.objects.create(nombre="Agregados")

        response = self.client.post(reverse("tanteros"), {
            "nombre": "Tantero Norte",
            "grupo": "Grupo B",
            "rubro": rubro.pk,
        })

        self.assertRedirects(response, reverse("tanteros"))
        tantero = Tantero.objects.get(nombre="Tantero Norte")
        self.assertEqual(tantero.rubro, rubro)

    def test_listado_muestra_registros(self):
        Obra.objects.create(nombre="Puente Norte", codigo="OB-001")

        response = self.client.get(reverse("obras"))

        self.assertContains(response, "OB-001")
        self.assertContains(response, "Puente Norte")
        self.assertEqual(len(response.context["registros"]), 1)

    def test_listado_vacio_muestra_mensaje(self):
        response = self.client.get(reverse("rubros"))

        self.assertContains(response, "Aún no hay registros.")

    def test_selector_de_rubros_solo_muestra_activos(self):
        Rubro.objects.create(nombre="Activo")
        Rubro.objects.create(nombre="Inactivo", activo=False)

        response = self.client.get(reverse("tanteros"))

        rubros_form = response.context["form"].fields["rubro"].queryset
        self.assertEqual([r.nombre for r in rubros_form], ["Activo"])

    def test_mensaje_de_exito_tras_alta(self):
        self.client.post(reverse("obras"), {
            "nombre": "Obra Nueva",
            "codigo": "OB-200",
            "activo": "on",
        })

        response = self.client.get(reverse("obras"))

        self.assertContains(response, "Obra registrada correctamente.")
