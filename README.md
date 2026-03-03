# 🐾 Cat vs Dog Image Classifier

A deep learning-powered image classification web app that identifies whether an uploaded image contains a cat or a dog. Built with a custom MobileNetV2 architecture, served via a highly performant FastAPI backend, and deployed on Hugging Face Spaces.

**🚀 Try it live:** [Cat vs Dog Classifier on Hugging Face](https://mayank214-cat-vs-dog-classifier.hf.space/)

---

## 📸 App Interface

|              Image Upload              |                  Prediction Result                  |
| :------------------------------------: | :-------------------------------------------------: |
| ![Upload Screen](assets/upload-ui.png) | ![Prediction Screen](assets/prediction-success.png) |

### 🎬 Demo

![Demo](assets/demo.gif)

_(Note: The UI features a custom minimalist dark theme with drag-and-drop functionality and instant image preview)._

---

## 🌟 Features

- **Deep Learning Model** - Pre-trained MobileNetV2 architecture for accurate predictions.
- **Fast Inference** - Lightweight model optimized for quick classification.
- **Modern Web Interface** - Custom high-contrast dark theme (Zinc/Black) built with vanilla HTML/CSS/JS.
- **Drag & Drop Upload** - Seamless file upload with instant visual thumbnail preview.
- **Auto Cleanup** - Uploaded images are automatically removed from the server via FastAPI Background Tasks to prevent memory leaks.
- **Docker Ready** - Containerized deployment configured for 16GB RAM cloud environments.

---

## 🛠️ Technologies

**Backend & AI:**

- Python 3.13
- TensorFlow / Keras (MobileNetV2 Transfer Learning)
- FastAPI & Uvicorn
- NumPy & Pillow

**Frontend:**

- HTML5 / CSS3 / JavaScript (Vanilla)
- Jinja2 Templates

---

## 🎯 Architecture

### Model Pipeline

1. **Image Upload** - User uploads an image via the web interface.
2. **Backend Validation** - Server validates file type and size.
3. **Preprocessing** - Image resized to 160x160 and normalized.
4. **Inference** - MobileNetV2 model predicts cat or dog.
5. **Background Cleanup** - Image is silently deleted from the server after 5 seconds.

### Model Architecture

```python
Sequential([
    Rescaling(1/127.5, offset=-1),     # Normalize to [-1, 1]
    MobileNetV2(include_top=False),    # Feature extraction (Weights frozen)
    GlobalAveragePooling2D(),          # Reduce dimensions
    Dropout(0.2),                      # Regularization
    Dense(1, activation='sigmoid')     # Binary classification
])
```

---

## 🚀 Quick Start (Run Locally)

### 1. Clone & Set Up Environment

```bash
git clone https://github.com/yourusername/cat-vs-dog-classifier.git
cd cat-vs-dog-classifier

python -m venv venv
source venv/Scripts/activate  # On Windows Git Bash
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Server

```bash
uvicorn main:app --reload
```

Navigate to http://127.0.0.1:8000 in your browser.

---

## ⚠️ Known Limitations

This model is a strict Binary Classifier. Because the model was never trained on a "Neither" class, if you upload an image of a car, a piece of text, or a landscape, the model will attempt to find patterns that vaguely resemble fur or ears and will be forced to classify it as either a Cat or a Dog.

---

## �‍💻 Author

**Mayank Kumar**

- GitHub: [@mayank-kumar214](https://github.com/mayank-kumar214)
- LinkedIn: [Mayank Kumar](https://linkedin.com/in/mayankconnects)
- Email: iammayank214@gmail.com

## 📄 License

MIT License - Open source and free to use.

## 🙏 Acknowledgments

- [TensorFlow](https://tensorflow.org/) for deep learning framework
- [FastAPI](https://fastapi.tiangolo.com/) for high-performance API
- [MobileNetV2](https://arxiv.org/abs/1801.04381) for transfer learning architecture
- Open Source Community for excellent documentation

## 📊 Project Stats

- **Language**: Python 3.13
- **Architecture**: MobileNetV2 Transfer Learning + FastAPI
- **Code Quality**: Production-ready, Docker containerized
- **Model Type**: Binary Image Classifier
- **Inference**: Real-time predictions
- **Deployment**: Hugging Face Spaces

---

⭐ **Star this repo if you found it helpful!** ⭐

_Built with ❤️ to demonstrate deep learning image classification with modern web deployment_
