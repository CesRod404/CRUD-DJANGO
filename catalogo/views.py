from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductoForm
from .models import Producto


##CRUD definido en views para pasar a la vista en templates de html

def lista_productos(request):
    # "Leer": obtenemos todos los registros de la tabla Producto.
    productos = Producto.objects.all()
    return render(request, 'catalogo/lista.html', {'productos': productos})


def crear_producto(request):
    # GET muestra el formulario vacío; POST trae los datos escritos por el usuario.
    formulario = ProductoForm(request.POST or None)
    if formulario.is_valid():
        formulario.save()  # "Crear": INSERT en SQLite.
        return redirect('catalogo:lista')
    return render(request, 'catalogo/formulario.html', {
        'formulario': formulario,
        'titulo': 'Agregar producto',
    })


def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    formulario = ProductoForm(request.POST or None, instance=producto)
    if formulario.is_valid():
        formulario.save()  # "Actualizar": UPDATE sobre este producto.
        return redirect('catalogo:lista')
    return render(request, 'catalogo/formulario.html', {
        'formulario': formulario,
        'titulo': 'Editar producto',
    })


def eliminar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()  # "Eliminar": DELETE en la base de datos.
        return redirect('catalogo:lista')
    return render(request, 'catalogo/confirmar_eliminacion.html', {'producto': producto})
