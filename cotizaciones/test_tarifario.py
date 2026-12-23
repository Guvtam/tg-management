from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from crm.models import Empresa, Oportunidad
from core.tarifario import POR_CODIGO
from .models import Cotizacion


class TarifarioTest(TestCase):
    def setUp(self):
        self.client.force_login(get_user_model().objects.create_user(username="ventas"))
        empresa = Empresa.objects.create(razon_social="Prueba")
        oportunidad = Oportunidad.objects.create(empresa=empresa, titulo="Sitio")
        self.cot = Cotizacion.objects.create(
            oportunidad=oportunidad, fecha_emision=date.today(), impuesto_porcentaje=0
        )
        self.url = reverse("cotizaciones:item_crear", args=[self.cot.pk])

    def test_cotizacion_mixta(self):
        self.assertEqual(len(POR_CODIGO), 35)
        for codigo, cantidad in [("TG28", 1), ("TG31", 12), ("TG25", 1), ("TG26", 1)]:
            response = self.client.get(self.url, {"tarifa": codigo})
            self.assertContains(response, "Cargar tarifa")
            datos = dict(response.context["form"].initial, cantidad=cantidad)
            response = self.client.post(self.url, datos)
            self.assertEqual(response.status_code, 302)
        self.assertEqual(self.cot.total, 1276780)
        plan = self.cot.items.get(unidad="Mes")
        self.assertEqual(plan.precio_unitario, 49900)
        self.assertEqual(plan.subtotal, 598800)

    def test_sin_conversion_implicita(self):
        self.cot.moneda = "USD"
        self.cot.save()
        response = self.client.get(self.url, {"tarifa": "TG31"})
        self.assertNotContains(response, "Cargar tarifa")
        self.assertNotIn("precio_unitario", response.context["form"].initial)
