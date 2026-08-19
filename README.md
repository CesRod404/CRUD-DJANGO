# CRUD: tienda de electrónicos

Este proyecto es una práctica de CRUD para administrar productos. CRUD significa:

| Letra | Operación | En esta tienda |
| --- | --- | --- |
| C | Create (crear) | Registrar un producto nuevo |
| R | Read (leer) | Ver la lista de productos |
| U | Update (actualizar) | Editar un producto existente |
| D | Delete (eliminar) | Borrar un producto |

## Ejecutar el proyecto

Abre PowerShell dentro de la carpeta `tienda_electronicos` y ejecuta:

```powershell
# Activa el Python aislado de este proyecto.
.\.venv\Scripts\Activate.ps1

# Inicia el servidor local.
python manage.py runserver
```

Visita `http://127.0.0.1:8000/`. Para detenerlo usa `Ctrl + C`.

Si PowerShell no te deja activar el entorno, usa directamente:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

## Mapa de archivos

```text
tienda_electronicos/
├── .venv/                    entorno virtual: dependencias aisladas
├── manage.py                 ejecuta comandos de Django
├── db.sqlite3                base de datos local (aparece tras migrate)
├── tienda_config/            configuración global del proyecto
│   ├── settings.py           apps instaladas, base de datos e idioma
│   └── urls.py               rutas principales
└── catalogo/                 aplicación de productos
    ├── models.py             estructura de la tabla Producto
    ├── forms.py              formulario y validación
    ├── views.py              lógica de las peticiones HTTP
    ├── urls.py               URL → vista
    ├── templates/            páginas HTML
    └── static/               CSS
```

## Cómo se conecta el frontend con el backend

Ejemplo: el usuario presiona **Agregar producto**.

```text
Navegador
  ↓ pide GET /nuevo/
catalogo/urls.py
  ↓ llama a crear_producto
catalogo/views.py
  ↓ renderiza el formulario HTML
catalogo/templates/catalogo/formulario.html
  ↓ el navegador muestra la página
```

Cuando el usuario llena el formulario y presiona **Guardar**:

```text
Formulario HTML (POST)
  ↓ incluye nombre, marca, precio y existencias
crear_producto en views.py
  ↓ ProductoForm valida los datos
forms.py
  ↓ formulario.save() crea un objeto Producto
models.py
  ↓ Django ejecuta INSERT
db.sqlite3
  ↓ redirect('/') vuelve a la lista
lista.html muestra el producto nuevo
```

El frontend es HTML y CSS: solo muestra los datos y manda formularios. El backend es Python/Django: recibe las peticiones, valida información y lee o modifica la base de datos.

## Base de datos y migraciones

El modelo `Producto` en `catalogo/models.py` equivale a una tabla. Sus atributos (`nombre`, `marca`, `precio` y `existencias`) se convierten en columnas. Django también crea una columna `id` automáticamente para identificar cada fila.

No escribimos SQL porque el ORM de Django lo genera. Por ejemplo:

```python
Producto.objects.all()       # SELECT
formulario.save()            # INSERT o UPDATE
producto.delete()            # DELETE
```

Al crear o cambiar un modelo, ejecuta siempre estos comandos en orden:

```powershell
python manage.py makemigrations
python manage.py migrate
```

- `makemigrations` crea un archivo con la descripción del cambio.
- `migrate` aplica el cambio a `db.sqlite3`.

## Configuración importante

En `tienda_config/settings.py`:

- `INSTALLED_APPS` contiene `catalogo`; sin eso Django ignoraría el modelo y las plantillas de esta app.
- `DATABASES` dice que se usará SQLite y dónde guardar el archivo.
- `LANGUAGE_CODE` y `TIME_ZONE` ajustan el idioma y zona horaria.
- `DEBUG = True` muestra errores detallados solo durante desarrollo. Nunca debe quedarse así al publicar un sitio.

En `tienda_config/urls.py`, `include('catalogo.urls')` le entrega las URL de inicio a la aplicación `catalogo`.

## Comandos para aprender

```powershell
# Crear las tablas por primera vez.
python manage.py migrate

# Crear las migraciones de Producto (se ejecuta tras modificar models.py).
python manage.py makemigrations

# Ejecutar pruebas automáticas del CRUD.
python manage.py test

# Crear cuenta para el administrador integrado.
python manage.py createsuperuser
```

Tras crear el superusuario, abre `http://127.0.0.1:8000/admin/`. Como `Producto` está registrado en `catalogo/admin.py`, también podrás gestionarlo desde ahí.

## Siguiente reto

Agrega un campo `descripcion = models.TextField(blank=True)` a `Producto`, ejecútale migraciones y muéstralo en el formulario y la tabla.
