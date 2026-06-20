from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

# Load model (from the "model" folder)
model = load_model('model/model.h5')

# Load and preprocess image
img = image.load_img('test.jpg', target_size=(64, 64))
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0) / 255.0

# Predict
prediction = model.predict(img_array)

print("Prediction:", prediction)
