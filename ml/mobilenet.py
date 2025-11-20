from tensorflow.keras.applications import MobileNet
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet import preprocess_input, decode_predictions
import numpy as np
import cv2
import os

class MobileNetModel:
    def __init__(self):
        self.model = MobileNet(weights='imagenet')

    def predict(self, img_path):
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        preds = self.model.predict(img_array)
        decoded_preds = decode_predictions(preds, top=3)[0]
        return decoded_preds

    def generate_images(self, img_path):
        original_image = cv2.imread(img_path)
        gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
        resonance_image = cv2.GaussianBlur(original_image, (15, 15), 0)

        # Save images
        base_name = os.path.splitext(os.path.basename(img_path))[0]
        cv2.imwrite(f'media/uploads/{base_name}_original.jpg', original_image)
        cv2.imwrite(f'media/uploads/{base_name}_resonance.jpg', resonance_image)
        cv2.imwrite(f'media/uploads/{base_name}_gray.jpg', gray_image)

        return {
            'original': f'media/uploads/{base_name}_original.jpg',
            'resonance': f'media/uploads/{base_name}_resonance.jpg',
            'gray': f'media/uploads/{base_name}_gray.jpg'
        }