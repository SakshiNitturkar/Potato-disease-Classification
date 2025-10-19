
from tensorflow.keras.preprocessing import image
import numpy as np
import tensorflow as tf
import os

IMG_SIZE = (224, 224)

def load_model(path):
    model = tf.keras.models.load_model(path)
    return model

def preprocess_image(file_bytes):
    from PIL import Image
    import io
    img = Image.open(io.BytesIO(file_bytes)).convert('RGB')
    img = img.resize(IMG_SIZE)
    arr = np.asarray(img) / 255.0
    arr = np.expand_dims(arr, axis=0)
    return arr
