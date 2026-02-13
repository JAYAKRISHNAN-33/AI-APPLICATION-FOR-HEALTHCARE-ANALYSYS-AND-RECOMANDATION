from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import numpy as np
import tensorflow as tf
import pickle
import cv2
from io import BytesIO
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = FastAPI(title="AI Rural Healthcare Assistant API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global model variables
disease_model = None
image_model = None
risk_model = None
scaler = None
label_encoder = None

# Symptom list
SYMPTOMS = ['fever', 'cough', 'fatigue', 'difficulty_breathing', 'headache', 
            'body_pain', 'sore_throat', 'runny_nose', 'nausea', 'vomiting',
            'diarrhea', 'chest_pain', 'loss_of_taste', 'loss_of_smell', 'rash']

# Request models
class SymptomRequest(BaseModel):
    symptoms: List[str]
    age: int
    gender: str
    has_chronic_disease: bool = False
    has_allergies: bool = False

class PredictionResponse(BaseModel):
    diseases: List[dict]
    risk_assessment: dict
    recommendation: dict

# Load models on startup
@app.on_event("startup")
async def load_models():
    global disease_model, image_model, risk_model, scaler, label_encoder
    
    try:
        # Load disease prediction model
        disease_model = tf.keras.models.load_model('../../models/disease_model.h5')
        
        with open('../../models/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        
        with open('../../models/label_encoder.pkl', 'rb') as f:
            label_encoder = pickle.load(f)
        
        # Load image model
        image_model = tf.keras.models.load_model('../../models/image_model.h5')
        
        # Load risk model
        risk_model = tf.keras.models.load_model('../../models/risk_model.h5')
        
        print("All models loaded successfully!")
    except Exception as e:
        print(f"Warning: Could not load models - {e}")
        print("Models need to be trained first. Run training scripts.")

@app.get("/")
async def root():
    return {
        "message": "AI Rural Healthcare Assistant API",
        "version": "1.0",
        "endpoints": ["/predict", "/analyze-image", "/health"]
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict_disease(request: SymptomRequest):
    """Predict disease from symptoms and assess risk"""
    try:
        # Convert symptoms to vector
        symptom_vector = [1 if symptom in request.symptoms else 0 for symptom in SYMPTOMS]
        symptom_array = np.array([symptom_vector])
        
        # Scale symptoms
        symptom_scaled = scaler.transform(symptom_array)
        
        # Predict diseases
        predictions = disease_model.predict(symptom_scaled, verbose=0)
        top_indices = np.argsort(predictions[0])[-3:][::-1]
        
        diseases = []
        for idx in top_indices:
            disease = label_encoder.inverse_transform([idx])[0]
            probability = float(predictions[0][idx] * 100)
            diseases.append({'disease': disease, 'probability': probability})
        
        # Prepare patient data for risk assessment
        age_normalized = request.age / 100
        gender_encoded = 1 if request.gender.lower() == 'male' else 0
        patient_data = np.array([[
            age_normalized,
            gender_encoded,
            1 if request.has_chronic_disease else 0,
            1 if request.has_allergies else 0
        ]])
        
        # Predict risk
        risk_prediction = risk_model.predict([symptom_scaled, patient_data], verbose=0)
        risk_levels = ['Low Risk', 'Moderate Risk', 'High Risk']
        risk_idx = np.argmax(risk_prediction[0])
        risk_level = risk_levels[risk_idx]
        
        risk_assessment = {
            'level': risk_level,
            'confidence': float(risk_prediction[0][risk_idx] * 100),
            'probabilities': {
                'low': float(risk_prediction[0][0] * 100),
                'moderate': float(risk_prediction[0][1] * 100),
                'high': float(risk_prediction[0][2] * 100)
            }
        }
        
        # Get recommendation
        recommendations = {
            'Low Risk': {
                'action': 'Home Care',
                'advice': 'Monitor symptoms, rest well, stay hydrated. Consult doctor if symptoms worsen.',
                'urgency': 'Non-urgent'
            },
            'Moderate Risk': {
                'action': 'Visit Primary Health Center',
                'advice': 'Seek medical consultation within 24 hours. Keep monitoring vital signs.',
                'urgency': 'Moderate'
            },
            'High Risk': {
                'action': 'Emergency Medical Attention',
                'advice': 'Seek immediate medical help. Visit nearest hospital emergency department.',
                'urgency': 'Urgent'
            }
        }
        
        recommendation = recommendations[risk_level]
        
        return {
            'diseases': diseases,
            'risk_assessment': risk_assessment,
            'recommendation': recommendation
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/analyze-image")
async def analyze_medical_image(file: UploadFile = File(...)):
    """Analyze medical image (skin disease, X-ray, etc.)"""
    try:
        # Read image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Preprocess
        img = cv2.resize(img, (224, 224))
        img = img / 255.0
        img = np.expand_dims(img, axis=0)
        
        # Predict
        predictions = image_model.predict(img, verbose=0)
        
        # Example classes (update based on your trained model)
        classes = ['Normal', 'Melanoma', 'Basal Cell Carcinoma', 'Actinic Keratosis']
        
        predicted_class = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class] * 100)
        
        return {
            'predicted_condition': classes[predicted_class] if predicted_class < len(classes) else 'Unknown',
            'confidence': confidence,
            'all_probabilities': {classes[i]: float(predictions[0][i] * 100) 
                                 for i in range(min(len(classes), len(predictions[0])))}
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis error: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "models_loaded": {
            "disease_model": disease_model is not None,
            "image_model": image_model is not None,
            "risk_model": risk_model is not None
        }
    }

@app.get("/symptoms")
async def get_symptoms():
    """Get list of available symptoms"""
    return {"symptoms": SYMPTOMS}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
