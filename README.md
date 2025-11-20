# Django MobileNet Render Project

Este proyecto es una aplicación web construida con Django que integra un modelo de red neuronal MobileNet para procesar imágenes. Permite a los usuarios subir imágenes y genera tres salidas: la imagen original, una imagen de resonancia y una superposición en escala de grises.

## Estructura del Proyecto

```
django-mobilenet-render
├── manage.py
├── requirements.txt
├── runtime.txt
├── Procfile
├── render.yaml
├── Dockerfile
├── README.md
├── mobilenet_project
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api
│   ├── migrations
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── serializers.py
│   ├── tests.py
│   ├── templates
│   │   └── api
│   │       ├── base.html
│   │       └── upload.html
│   └── static
│       └── api
│           ├── css
│           │   └── styles.css
│           └── js
│               └── app.js
├── ml
│   ├── __init__.py
│   ├── mobilenet.py
│   ├── trainer.py
│   └── utils.py
├── media
│   └── uploads
├── scripts
│   └── preprocess.py
└── docs
    └── deployment.md
```

## Requisitos

Asegúrate de tener instaladas las siguientes dependencias en tu entorno:

- Django
- TensorFlow o Keras (para MobileNet)
- Otras bibliotecas necesarias que se especificarán en `requirements.txt`

## Configuración

1. Clona el repositorio en tu máquina local.
2. Navega al directorio del proyecto.
3. Crea un entorno virtual y actívalo.
4. Instala las dependencias ejecutando:

   ```
   pip install -r requirements.txt
   ```

5. Configura la base de datos en `settings.py`.
6. Realiza las migraciones necesarias:

   ```
   python manage.py migrate
   ```

7. Inicia el servidor de desarrollo:

   ```
   python manage.py runserver
   ```

## Despliegue en Render

Para desplegar la aplicación en Render, asegúrate de tener configurados los siguientes archivos:

- `Procfile`: Define cómo se ejecutará la aplicación.
- `render.yaml`: Contiene la configuración específica para el despliegue.

Sigue las instrucciones en `docs/deployment.md` para un despliegue exitoso.

## Uso

Accede a la interfaz gráfica en `http://localhost:8000` para subir imágenes. El modelo procesará la imagen y generará las tres salidas mencionadas.

## Contribuciones

Las contribuciones son bienvenidas. Si deseas contribuir, por favor abre un issue o un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.