from django.test import TestCase
from django.urls import reverse
from .models import YourModel  # Reemplaza 'YourModel' con el modelo que estés utilizando

class ImageUploadTests(TestCase):
    def setUp(self):
        self.url = reverse('image_upload')  # Asegúrate de que esta URL esté definida en tus urls.py

    def test_image_upload(self):
        with open('path/to/test/image.jpg', 'rb') as img:
            response = self.client.post(self.url, {'image': img})
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, 'Imagen procesada con éxito')  # Cambia esto según tu mensaje de éxito

    def test_image_upload_invalid(self):
        response = self.client.post(self.url, {'image': ''})
        self.assertEqual(response.status_code, 400)  # Cambia esto según tu manejo de errores
        self.assertContains(response, 'Este campo es obligatorio.')  # Cambia esto según tu mensaje de error

    def test_image_processing(self):
        with open('path/to/test/image.jpg', 'rb') as img:
            response = self.client.post(self.url, {'image': img})
            # Verifica que se generen las imágenes esperadas
            self.assertTrue(YourModel.objects.filter(original_image='expected/path/original.jpg').exists())
            self.assertTrue(YourModel.objects.filter(resonance_image='expected/path/resonance.jpg').exists())
            self.assertTrue(YourModel.objects.filter(superimposed_image='expected/path/superimposed.jpg').exists())