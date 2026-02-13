import numpy as np
import pandas as pd
import pickle
import os

print("=" * 60)
print("JK HEALTHCARE - MODEL TRAINING (Simplified)")
print("=" * 60)

# Create models directory
os.makedirs('models', exist_ok=True)

# Expanded symptoms and diseases
SYMPTOMS = ['fever', 'cough', 'fatigue', 'difficulty_breathing', 'headache', 
            'body_pain', 'sore_throat', 'runny_nose', 'nausea', 'vomiting',
            'diarrhea', 'chest_pain', 'loss_of_taste', 'loss_of_smell', 'rash',
            'chills', 'sweating', 'weakness', 'dizziness', 'joint_pain',
            'muscle_pain', 'abdominal_pain', 'back_pain', 'loss_of_appetite',
            'weight_loss', 'night_sweats', 'swollen_lymph_nodes', 'bleeding',
            'bruising', 'pale_skin']

DISEASES = ['Common Cold', 'Flu', 'COVID-19', 'Malaria', 'Typhoid', 
            'Dengue', 'Pneumonia', 'Gastroenteritis', 'Migraine', 'Allergy',
            'Tuberculosis', 'Diabetes', 'Hypertension', 'Asthma', 'Bronchitis',
            'Sinusitis', 'Tonsillitis', 'Urinary Tract Infection', 'Anemia', 'Arthritis']

# Disease-symptom patterns
disease_patterns = {
    'Common Cold': ['fever', 'cough', 'runny_nose', 'sore_throat', 'fatigue'],
    'Flu': ['fever', 'cough', 'body_pain', 'headache', 'fatigue', 'chills'],
    'COVID-19': ['fever', 'cough', 'fatigue', 'loss_of_taste', 'loss_of_smell', 'difficulty_breathing'],
    'Malaria': ['fever', 'chills', 'sweating', 'headache', 'nausea', 'vomiting', 'fatigue'],
    'Typhoid': ['fever', 'headache', 'abdominal_pain', 'weakness', 'loss_of_appetite'],
    'Dengue': ['fever', 'headache', 'joint_pain', 'muscle_pain', 'rash', 'bleeding'],
    'Pneumonia': ['fever', 'cough', 'chest_pain', 'difficulty_breathing', 'fatigue'],
    'Gastroenteritis': ['nausea', 'vomiting', 'diarrhea', 'abdominal_pain', 'fever'],
    'Migraine': ['headache', 'nausea', 'dizziness', 'fatigue'],
    'Allergy': ['runny_nose', 'cough', 'rash', 'difficulty_breathing'],
    'Tuberculosis': ['cough', 'fever', 'night_sweats', 'weight_loss', 'fatigue', 'chest_pain'],
    'Diabetes': ['fatigue', 'weight_loss', 'weakness', 'dizziness'],
    'Hypertension': ['headache', 'dizziness', 'chest_pain', 'fatigue'],
    'Asthma': ['difficulty_breathing', 'cough', 'chest_pain'],
    'Bronchitis': ['cough', 'chest_pain', 'fatigue', 'difficulty_breathing'],
    'Sinusitis': ['headache', 'runny_nose', 'cough'],
    'Tonsillitis': ['sore_throat', 'fever', 'swollen_lymph_nodes'],
    'Urinary Tract Infection': ['abdominal_pain', 'fever'],
    'Anemia': ['fatigue', 'weakness', 'pale_skin', 'dizziness', 'headache'],
    'Arthritis': ['joint_pain', 'weakness', 'fatigue']
}

print("\nDisease patterns loaded for 20 diseases")
print("30 symptoms configured")

# Save disease patterns
with open('models/disease_patterns.pkl', 'wb') as f:
    pickle.dump(disease_patterns, f)

with open('models/symptoms.pkl', 'wb') as f:
    pickle.dump(SYMPTOMS, f)

with open('models/diseases.pkl', 'wb') as f:
    pickle.dump(DISEASES, f)

print("\n" + "=" * 60)
print("TRAINING DATA PREPARED!")
print("=" * 60)
print(f"\n20 Diseases configured")
print(f"30 Symptoms mapped")
print(f"Disease patterns saved")
print(f"\nAll data saved in 'models/' directory")
print("\nYou can now run: streamlit run app_simple.py")
print("=" * 60)
