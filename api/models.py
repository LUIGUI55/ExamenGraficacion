from django.db import models

class ImageUpload(models.Model):
    original_image = models.ImageField(upload_to='uploads/originals/')
    resonance_image = models.ImageField(upload_to='uploads/resonances/', blank=True, null=True)
    grayscale_overlay = models.ImageField(upload_to='uploads/overlays/', blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ImageUpload {self.id} - Uploaded at {self.uploaded_at}"