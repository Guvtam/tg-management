from django import forms

from .tarifario import TARIFARIO


class ServicioInput(forms.TextInput):
    template_name = "core/servicio_tg.html"

    def get_context(self, name, value, attrs):
        context = super().get_context(name, value, attrs)
        attributes = context["widget"]["attrs"]
        attributes["list"] = f"servicios-{attributes.get('id', name)}"
        context["tarifario"] = TARIFARIO
        return context
