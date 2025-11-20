import os
import cv2
import numpy as np

def preprocess_image(image_path):
    # Cargar la imagen original
    original_image = cv2.imread(image_path)
    
    # Generar la imagen de resonancia (simulación)
    resonance_image = cv2.GaussianBlur(original_image, (15, 15), 0)
    
    # Convertir la imagen a escala de grises
    gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    
    # Superposición de la imagen original y la imagen en escala de grises
    gray_colored = cv2.cvtColor(gray_image, cv2.COLOR_GRAY2BGR)
    overlay_image = cv2.addWeighted(original_image, 0.5, gray_colored, 0.5, 0)
    
    # Guardar las imágenes procesadas
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    cv2.imwrite(f'media/uploads/{base_name}_original.png', original_image)
    cv2.imwrite(f'media/uploads/{base_name}_resonance.png', resonance_image)
    cv2.imwrite(f'media/uploads/{base_name}_overlay.png', overlay_image)

    return {
        'original': f'media/uploads/{base_name}_original.png',
        'resonance': f'media/uploads/{base_name}_resonance.png',
        'overlay': f'media/uploads/{base_name}_overlay.png'
    }