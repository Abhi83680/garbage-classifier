# ♻️ IWI - Intelligent Waste Identification & Garbage Classifier

An AI-powered web application that classifies waste materials into six primary recycling categories using Deep Learning (TensorFlow/Keras), Computer Vision (OpenCV), and Flask. Features a modern, responsive SaaS-style web interface with file upload dropzone, live webcam photo capture, real-time predictions, and recycling disposal guides.

---

## 🌟 Key Features

- **Multi-Class Waste Identification**: Automatically classifies garbage into **Cardboard**, **Glass**, **Metal**, **Paper**, **Plastic**, and **Trash**.
- **Dual Input Modes**:
  - 📁 **File Upload Dropzone**: Drag-and-drop or choose any local image file (`.jpg`, `.png`, `.jpeg`, etc.).
  - 📷 **Live Webcam Capture**: Stream video directly in your browser and capture photos for instant AI inference.
- **Modern Responsive Interface**: Built with Bootstrap 5, custom CSS design system, Google Fonts (`Inter` & `Plus Jakarta Sans`), glassmorphic navigation, and subtle micro-interactions across Desktop, Tablet, and Mobile displays.
- **Recycling & Educational Guide**: Provides specific recycling handling instructions and environmental impact statistics for each material stream.

---

## 🛠️ Cross-Platform Setup & Quick Start

Follow these steps to run the application on **Windows**, **macOS**, or **Linux**.

### Prerequisites
- **Python 3.9+** (Python 3.9, 3.10, or 3.11 recommended for TensorFlow compatibility).
- **Git** (optional).

---

### Step 1: Clone or Download the Project
```bash
git clone https://github.com/Abhi83680/garbage-classifier.git
cd garbage-classifier
```

---

### Step 2: Create & Activate Virtual Environment

Creating a virtual environment ensures dependencies do not conflict with your system Python packages.

#### 🪟 Windows (Command Prompt):
```cmd
python -m venv venv
venv\Scripts\activate
```

#### 🪟 Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### 🍎 macOS / 🐧 Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Step 3: Install Required Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### Step 4: Run the Application
```bash
python app.py
```

---

### Step 5: Open in Web Browser
Open your web browser and navigate to:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)** or **[http://localhost:5000](http://localhost:5000)**

---

## 📁 Project Structure

```
garbage-classifier/
├── app.py                # Main Flask application backend & ML model engine
├── model/
│   ├── model.h5          # Trained Keras/TensorFlow classification model
│   └── garbage.py        # Model training script & data pipeline
├── static/
│   ├── style.css         # Custom modern SaaS CSS design system
│   └── *.jpeg            # Material category thumbnail icons
├── templates/
│   ├── base.html         # Base template with glassmorphic navbar & footer
│   ├── index.html        # Classification tool & webcam capture page
│   ├── home.html         # Landing page with material categories grid
│   ├── submit.html       # Prediction results & recycling guide page
│   └── contact-us.html   # Developer profile & skills showcase
├── uploads/              # Storage directory for user uploaded images
├── requirements.txt      # Python dependencies specification
└── README.md             # Project documentation & setup guide
```

---

## 🔧 Troubleshooting & FAQs

#### Q: `ModuleNotFoundError: No module named 'flask'`
> **A:** Make sure you activated the virtual environment (`venv\Scripts\activate` on Windows or `source venv/bin/activate` on Mac/Linux) before running `python app.py`.

#### Q: Camera feed isn't opening in the browser
> **A:** Allow browser permissions to access your camera device when prompted. Ensure no other application (like Zoom or Teams) is locking the webcam.

---

## 👨‍💻 Developer & Credits

- **Developer**: Abhishek Singh (B.Tech Computer Science & AI)
- **Email**: [Abhisheksigh83680@gmail.com](mailto:Abhisheksigh83680@gmail.com)
- **LinkedIn**: [Abhishek Singh](https://www.linkedin.com/in/abhishek-singh-859b3526b)