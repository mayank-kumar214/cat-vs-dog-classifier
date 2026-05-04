import os
import warnings
import traceback

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings("ignore")

import shutil
import asyncio
import numpy as np
import tensorflow as tf
from fastapi import FastAPI, File, UploadFile, Request, BackgroundTasks
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

os.makedirs("static", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "dog_cat_model.keras")

try:
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(160, 160, 3),
        include_top=False,
        weights=None
    )
    base_model.trainable = False

    model = tf.keras.Sequential([
        tf.keras.layers.Rescaling(1. / 127.5, offset=-1, input_shape=(160, 160, 3)),
        base_model,
        tf.keras.layers.GlobalAveragePooling2D(),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(1, activation='sigmoid')
    ])

    model.load_weights(MODEL_PATH)
    print("Model weights loaded successfully!")
except Exception as e:
    print(f"Failed to load model on startup: {e}")
    model = None

async def cleanup_image(filepath: str):
    """Remove uploaded image after delay."""
    await asyncio.sleep(5)
    if os.path.exists(filepath):
        os.remove(filepath)
        print(f"Cleaned up: {filepath}")

def predict_image(img_path):
    if model is None:
        return "Error: The AI model failed to load on server startup."

    img = tf.keras.utils.load_img(img_path, target_size=(160, 160))
    img_array = tf.keras.utils.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0][0]
    return "It's a Dog 🐶" if float(prediction) > 0.5 else "It's a Cat 🐱"

@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="index.html"
    )

@app.post("/")
async def predict(
        request: Request,
        file: UploadFile = File(...),
        background_tasks: BackgroundTasks = BackgroundTasks()
):
    try:
        filepath = f"static/{file.filename}"
        content = await file.read()
        with open(filepath, "wb") as f:
            f.write(content)

        result = predict_image(filepath)
        background_tasks.add_task(cleanup_image, filepath)
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "prediction": result,
                "image_path": filepath
            }
        )
    except Exception as e:
        traceback.print_exc()
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "prediction": f"Crash Log: {str(e)}",
                "image_path": ""
            }
        )
