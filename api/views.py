from django.shortcuts import render
from django.http import JsonResponse
from .forms import ImageUploadForm
from .ml.trainer import train_model
from .ml.utils import process_image
import os

def upload_image(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = request.FILES['image']
            image_path = os.path.join('media/uploads', image.name)
            with open(image_path, 'wb+') as destination:
                for chunk in image.chunks():
                    destination.write(chunk)

            original_image, resonance_image, overlay_image = train_model(image_path)

            return JsonResponse({
                'original_image': original_image,
                'resonance_image': resonance_image,
                'overlay_image': overlay_image
            })
    else:
        form = ImageUploadForm()
    return render(request, 'api/upload.html', {'form': form})