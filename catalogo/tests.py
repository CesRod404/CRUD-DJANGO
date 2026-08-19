from django.test import TestCase
from django.urls import reverse

from .models import Producto


class ProductoCrudTests(TestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Mouse inalámbrico', marca='Logitech', precio='399.00', existencias=12
        )

    def test_listar_productos(self):
        respuesta = self.client.get(reverse('catalogo:lista'))
        self.assertContains(respuesta, 'Mouse inalámbrico')

    def test_crear_producto(self):
        self.client.post(reverse('catalogo:crear'), {
            'nombre': 'Teclado mecánico', 'marca': 'Redragon',
            'precio': '899.00', 'existencias': 5,
        })
        self.assertTrue(Producto.objects.filter(nombre='Teclado mecánico').exists())

    def test_editar_producto(self):
        self.client.post(reverse('catalogo:editar', args=[self.producto.id]), {
            'nombre': 'Mouse gamer', 'marca': 'Logitech',
            'precio': '450.00', 'existencias': 10,
        })
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.nombre, 'Mouse gamer')

    def test_eliminar_producto(self):
        self.client.post(reverse('catalogo:eliminar', args=[self.producto.id]))
        self.assertFalse(Producto.objects.filter(id=self.producto.id).exists())
