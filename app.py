from flask import Flask, render_template, request, Response
from werkzeug.utils import secure_filename
from PIL import Image
import numpy as np
import os
import cv2
import base64

from tensorflow.keras.models import load_model

# -------------------- Flask App -------------------- #
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# -------------------- Load Model -------------------- #
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, 'model', 'model.h5')
model = load_model(model_path)
class_names = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

print("Model input shape:", model.input_shape)  # For debugging

# -------------------- Preprocess Image -------------------- #
def preprocess_image(image_path):
    """
    Preprocess image to match model input
    """
    _, height, width, channels = model.input_shape

    img = Image.open(image_path).convert('RGB')  # Ensure 3 channels
    img = img.resize((width, height))            # Resize to model input
    img_array = np.array(img) / 255.0           # Normalize
    return np.expand_dims(img_array, axis=0)    # Add batch dimension

# -------------------- Routes -------------------- #
@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    filename = None
    if request.method == 'POST':
        file = request.files.get('image')
        captured_data = request.form.get('captured_image')

        path = None

        if file and file.filename != '':
            filename = secure_filename(file.filename)
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(path)
        elif captured_data and captured_data != '':
            header, encoded = captured_data.split(",", 1)
            data = base64.b64decode(encoded)
            filename = "captured_image.jpg"
            path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            with open(path, "wb") as f:
                f.write(data)

        if path:
            img_tensor = preprocess_image(path)
            probs = model.predict(img_tensor)[0]
            top_index = np.argmax(probs)
            prediction = f"{class_names[top_index]} ({probs[top_index]*100:.2f}%)"

    return render_template('index.html', prediction=prediction, filename=filename)

@app.route('/submit', methods=['POST'])
def submit():
    # Alias route for handling form submissions
    return index()

@app.route('/camera_feed')
def camera_feed():
    return Response(camera_stream(), mimetype='multipart/x-mixed-replace; boundary=frame')

def camera_stream():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        _, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
    cap.release()

@app.route('/home', methods=['GET'])
def home():
    return render_template('home.html')

@app.route('/contact-us', methods=['GET'])
def contact_us():
    return render_template('contact-us.html')

# -------------------- Run App -------------------- #
if __name__ == '__main__':
    app.run(debug=True)
