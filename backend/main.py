
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import uvicorn
import os
from models.model_utils import load_model, preprocess_image
import numpy as np

app = FastAPI(title="Potato Disease Classifier")

MODEL_PATH = os.path.join(os.getcwd(), "..", "models", "potato_model.h5")
if not os.path.exists(MODEL_PATH):
    # allow running from repo root during dev
    MODEL_PATH = os.path.join(os.getcwd(), "models", "potato_model.h5")

model = None
class_indices = None

@app.on_event("startup")
def startup_event():
    global model, class_indices
    try:
        model = load_model(MODEL_PATH)
        # try to infer class names from model (if saved with metadata) or expect a classes.json
        classes_file = os.path.join(os.getcwd(), "..", "data", "classes.json")
        if os.path.exists(classes_file):
            import json
            with open(classes_file, 'r') as f:
                class_indices = json.load(f)
        else:
            # fallback placeholder
            class_indices = { "0": "healthy", "1": "early_blight", "2": "late_blight" }
    except Exception as e:
        print("Warning: model not loaded. Place your model at models/potato_model.h5", e)

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contents = await file.read()
    if model is None:
        return JSONResponse({"error": "Model not loaded. Train and save model to models/potato_model.h5"}, status_code=500)
    arr = preprocess_image(contents)
    preds = model.predict(arr)
    idx = int(np.argmax(preds, axis=1)[0])
    # reverse mapping (if class_indices is dict label->name)
    name = class_indices.get(str(idx), class_indices.get(idx, str(idx)))
    return {"prediction": name, "confidence": float(np.max(preds))}

if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)
