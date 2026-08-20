from django import forms

from .models import Producto

##Este es el forma para guardar los campos y validar los datos 

class ProductoForm(forms.ModelForm):

    class Meta:
        model = Producto
        fields = ['nombre', 'marca', 'precio', 'existencias']
        widgets = {
            'precio': forms.NumberInput(attrs={'min': 0, 'step': '0.01'}),
            'existencias': forms.NumberInput(attrs={'min': 0}),
        }
