from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import random

app = FastAPI(title="AI Rural Healthcare Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYMPTOMS = ['fever', 'cough', 'fatigue', 'difficulty_breathing', 'headache', 
            'body_pain', 'sore_throat', 'runny_nose', 'nausea', 'vomiting',
            'diarrhea', 'chest_pain', 'loss_of_taste', 'loss_of_smell', 'rash']

DISEASES = ['Common Cold', 'Flu', 'COVID-19', 'Malaria', 'Typhoid', 
            'Dengue', 'Pneumonia', 'Gastroenteritis', 'Migraine', 'Allergy']

class SymptomRequest(BaseModel):
    symptoms: List[str]
    age: int
    gender: str
    has_chronic_disease: bool = False
    has_allergies: bool = False

@app.get("/")
async def root():
    return {
        "message": "AI Rural Healthcare Assistant API",
        "version": "1.0",
        "status": "running",
        "endpoints": ["/predict", "/symptoms", "/health"]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Backend is running"}

@app.get("/symptoms")
async def get_symptoms():
    return {"symptoms": SYMPTOMS}

@app.post("/predict")
async def predict_disease(request: SymptomRequest):
    try:
        # Simple rule-based prediction for demo
        diseases = []
        
        # Generate predictions based on symptoms
        if 'fever' in request.symptoms and 'cough' in request.symptoms:
            diseases.append({'disease': 'Flu', 'probability': 75.5})
            diseases.append({'disease': 'COVID-19', 'probability': 15.2})
            diseases.append({'disease': 'Common Cold', 'probability': 9.3})
        elif 'headache' in request.symptoms:
            diseases.append({'disease': 'Migraine', 'probability': 65.0})
            diseases.append({'disease': 'Common Cold', 'probability': 25.0})
            diseases.append({'disease': 'Flu', 'probability': 10.0})
        else:
            # Random predictions for other cases
            selected = random.sample(DISEASES, 3)
            probs = [60.0, 25.0, 15.0]
            diseases = [{'disease': d, 'probability': p} for d, p in zip(selected, probs)]
        
        # Risk assessment
        risk_level = 'Low Risk'
        if len(request.symptoms) > 5 or request.age > 60 or request.has_chronic_disease:
            risk_level = 'High Risk'
        elif len(request.symptoms) > 3:
            risk_level = 'Moderate Risk'
        
        risk_assessment = {
            'level': risk_level,
            'confidence': 85.0,
            'probabilities': {
                'low': 20.0 if risk_level == 'High Risk' else (40.0 if risk_level == 'Moderate Risk' else 80.0),
                'moderate': 30.0 if risk_level == 'High Risk' else (50.0 if risk_level == 'Moderate Risk' else 15.0),
                'high': 50.0 if risk_level == 'High Risk' else (10.0 if risk_level == 'Moderate Risk' else 5.0)
            }
        }
        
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
        
        return {
            'diseases': diseases,
            'risk_assessment': risk_assessment,
            'recommendation': recommendations[risk_level]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    print("Starting AI Rural Healthcare Assistant Backend...")
    print("API will be available at: http://localhost:8000")
    print("API Documentation at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
