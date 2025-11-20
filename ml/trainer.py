from keras.applications import MobileNet
from keras.preprocessing.image import load_img, img_to_array
from keras.models import Model
import numpy as np
import cv2
import os

class MobileNetTrainer:
    def __init__(self):
        self.model = MobileNet(weights='imagenet', include_top=False)
    
    def preprocess_image(self, image_path):
        img = load_img(image_path, target_size=(224, 224))
        img_array = img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0
        return img_array

    def generate_images(self, image_path):
        original_image = cv2.imread(image_path)
        processed_image = self.preprocess_image(image_path)

        # Generate feature map
        feature_map = self.model.predict(processed_image)

        # Create resonance image (for demonstration, we will just use the feature map)
        resonance_image = feature_map[0]
        resonance_image = cv2.resize(resonance_image, (original_image.shape[1], original_image.shape[0]))
        resonance_image = cv2.normalize(resonance_image, None, 0, 255, cv2.NORM_MINMAX)
        resonance_image = np.array(resonance_image, dtype=np.uint8)

        # Create grayscale image
        gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

        # Create superposition image
        superposition_image = cv2.addWeighted(original_image, 0.5, cv2.cvtColor(gray_image, cv2.COLOR_GRAY2BGR), 0.5, 0)

        return original_image, resonance_image, superposition_image

    def save_images(self, original, resonance, superposition, output_dir):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        cv2.imwrite(os.path.join(output_dir, 'original_image.jpg'), original)
        cv2.imwrite(os.path.join(output_dir, 'resonance_image.jpg'), resonance)
        cv2.imwrite(os.path.join(output_dir, 'superposition_image.jpg'), superposition)

    def train(self, image_path, output_dir):
        original, resonance, superposition = self.generate_images(image_path)
        self.save_images(original, resonance, superposition, output_dir)