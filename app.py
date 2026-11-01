from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import tensorflow as tf
import pickle

# Initialize FastAPI app
app = FastAPI(title="Breast Cancer Prediction API", version="1.0")

# Load trained model and scaler
model = tf.keras.models.load_model("breast_cancer_ann.keras")
with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

class_names = ['malignant', 'benign']

# Define request body structure using Pydantic
class TumorFeatures(BaseModel):
    features: list[float]  # Expects a list of 30 numerical feature values

@app.get("/")
def home():
    return {"message": "Welcome to the Breast Cancer ANN Prediction API. Go to /docs for interactive API docs."}

@app.post("/predict")
def predict(data: TumorFeatures):
    # Convert input list to numpy array and reshape for single sample
    input_data = np.array(data.features).reshape(1, -1)
    
    # Scale features
    scaled_data = scaler.transform(input_data)
    
    # Make prediction
    prediction_prob = float(model.predict(scaled_data)[0][0])
    
    # Threshold at 0.5 (0 = malignant, 1 = benign based on sklearn dataset convention, verify your target mapping)
    # Note: In sklearn breast_cancer: 0 = malignant, 1 = benign
    predicted_class_idx = 1 if prediction_prob >= 0.5 else 0
    predicted_label = class_names[predicted_class_idx]
    
    return {
        "probability": prediction_prob,
        "prediction": predicted_label
    }