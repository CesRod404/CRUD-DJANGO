from django import forms

from .models import Producto


class ProductoForm(forms.ModelForm):
    """Django genera los campos HTML y valida los datos con este formulario."""

    class Meta:
        model = Producto
        fields = ['nombre', 'marca', 'precio', 'existencias']
        widgets = {
            'precio': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
            'existencias': forms.NumberInput(attrs={'min': 0}),
        }
