import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle
import os

print("=" * 60)
print("JK HEALTHCARE - COMPREHENSIVE MODEL TRAINING")
print("=" * 60)

# Create models directory
os.makedirs('models', exist_ok=True)

# ============================================
# 1. DISEASE PREDICTION MODEL
# ============================================
print("\n[1/3] Training Disease Prediction Model...")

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

# Generate comprehensive training data
np.random.seed(42)
n_samples = 10000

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
    'Asthma': ['difficulty_breathing', 'cough', 'chest_pain', 'wheezing'],
    'Bronchitis': ['cough', 'chest_pain', 'fatigue', 'difficulty_breathing'],
    'Sinusitis': ['headache', 'runny_nose', 'facial_pain', 'cough'],
    'Tonsillitis': ['sore_throat', 'fever', 'difficulty_swallowing', 'swollen_lymph_nodes'],
    'Urinary Tract Infection': ['abdominal_pain', 'fever', 'burning_sensation'],
    'Anemia': ['fatigue', 'weakness', 'pale_skin', 'dizziness', 'headache'],
    'Arthritis': ['joint_pain', 'stiffness', 'swelling', 'fatigue']
}

data = []
for _ in range(n_samples):
    disease = np.random.choice(DISEASES)
    symptom_vector = [0] * len(SYMPTOMS)
    
    # Add primary symptoms for the disease
    if disease in disease_patterns:
        for symptom in disease_patterns[disease]:
            if symptom in SYMPTOMS:
                idx = SYMPTOMS.index(symptom)
                symptom_vector[idx] = 1
    
    # Add some random noise (other symptoms)
    num_random = np.random.randint(0, 3)
    random_indices = np.random.choice(len(SYMPTOMS), num_random, replace=False)
    for idx in random_indices:
        symptom_vector[idx] = 1
    
    data.append(symptom_vector + [disease])

df = pd.DataFrame(data, columns=SYMPTOMS + ['disease'])

# Prepare data
X = df[SYMPTOMS].values
y = df['disease'].values

# Encode labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)

# Build model
model = Sequential([
    Dense(256, activation='relu', input_shape=(len(SYMPTOMS),)),
    BatchNormalization(),
    Dropout(0.4),
    
    Dense(512, activation='relu'),
    BatchNormalization(),
    Dropout(0.5),
    
    Dense(256, activation='relu'),
    BatchNormalization(),
    Dropout(0.4),
    
    Dense(128, activation='relu'),
    Dropout(0.3),
    
    Dense(len(DISEASES), activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Train
print("Training Disease Prediction Model...")
history = model.fit(X_train, y_train, validation_split=0.2, epochs=50, batch_size=32, verbose=1)

# Evaluate
test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
print(f"✓ Disease Model - Test Accuracy: {test_acc*100:.2f}%")

# Save
model.save('models/disease_model.h5')
with open('models/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)
with open('models/label_encoder.pkl', 'wb') as f:
    pickle.dump(label_encoder, f)

print("✓ Disease Prediction Model saved!")

# ============================================
# 2. RISK ASSESSMENT MODEL
# ============================================
print("\n[2/3] Training Risk Assessment Model...")

# Generate risk assessment data
risk_data = []
for _ in range(8000):
    # Symptom features
    num_symptoms = np.random.randint(0, 15)
    symptom_vector = [0] * len(SYMPTOMS)
    symptom_indices = np.random.choice(len(SYMPTOMS), num_symptoms, replace=False)
    for idx in symptom_indices:
        symptom_vector[idx] = 1
    
    # Patient features
    age = np.random.randint(1, 90)
    gender = np.random.randint(0, 2)
    has_chronic = np.random.randint(0, 2)
    has_allergies = np.random.randint(0, 2)
    
    # Determine risk level
    risk_score = num_symptoms * 2 + (age / 20) + has_chronic * 5
    if risk_score < 8:
        risk = 0  # Low
    elif risk_score < 15:
        risk = 1  # Moderate
    else:
        risk = 2  # High
    
    risk_data.append(symptom_vector + [age/100, gender, has_chronic, has_allergies, risk])

risk_df = pd.DataFrame(risk_data, columns=SYMPTOMS + ['age', 'gender', 'chronic', 'allergies', 'risk'])

# Prepare data
X_symptoms = risk_df[SYMPTOMS].values
X_patient = risk_df[['age', 'gender', 'chronic', 'allergies']].values
y_risk = risk_df['risk'].values

# Scale
X_symptoms_scaled = scaler.transform(X_symptoms)

# Split
X_sym_train, X_sym_test, X_pat_train, X_pat_test, y_risk_train, y_risk_test = train_test_split(
    X_symptoms_scaled, X_patient, y_risk, test_size=0.2, random_state=42
)

# Build multi-input model
from tensorflow.keras.layers import Input, Concatenate
from tensorflow.keras.models import Model

symptom_input = Input(shape=(len(SYMPTOMS),), name='symptom_input')
x1 = Dense(128, activation='relu')(symptom_input)
x1 = BatchNormalization()(x1)
x1 = Dropout(0.3)(x1)
x1 = Dense(64, activation='relu')(x1)

patient_input = Input(shape=(4,), name='patient_input')
x2 = Dense(32, activation='relu')(patient_input)
x2 = BatchNormalization()(x2)
x2 = Dropout(0.2)(x2)
x2 = Dense(16, activation='relu')(x2)

combined = Concatenate()([x1, x2])
x = Dense(64, activation='relu')(combined)
x = Dropout(0.3)(x)
x = Dense(32, activation='relu')(x)
output = Dense(3, activation='softmax', name='risk_output')(x)

risk_model = Model(inputs=[symptom_input, patient_input], outputs=output)
risk_model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Train
print("Training Risk Assessment Model...")
risk_history = risk_model.fit(
    [X_sym_train, X_pat_train], y_risk_train,
    validation_split=0.2, epochs=40, batch_size=32, verbose=1
)

# Evaluate
risk_loss, risk_acc = risk_model.evaluate([X_sym_test, X_pat_test], y_risk_test, verbose=0)
print(f"✓ Risk Model - Test Accuracy: {risk_acc*100:.2f}%")

# Save
risk_model.save('models/risk_model.h5')
print("✓ Risk Assessment Model saved!")

# ============================================
# 3. MEDICAL IMAGE CLASSIFIER (Simple version)
# ============================================
print("\n[3/3] Creating Medical Image Classifier...")

# Create a simple placeholder model (for demonstration)
from tensorflow.keras.applications import MobileNetV2

img_model = Sequential([
    MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights='imagenet'),
    tf.keras.layers.GlobalAveragePooling2D(),
    Dense(256, activation='relu'),
    Dropout(0.5),
    Dense(128, activation='relu'),
    Dropout(0.3),
    Dense(10, activation='softmax')  # 10 image classes
])

img_model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
img_model.save('models/image_model.h5')
print("✓ Image Classification Model created!")

# ============================================
# SUMMARY
# ============================================
print("\n" + "=" * 60)
print("TRAINING COMPLETE!")
print("=" * 60)
print(f"\n✓ Disease Prediction Model: {test_acc*100:.2f}% accuracy")
print(f"✓ Risk Assessment Model: {risk_acc*100:.2f}% accuracy")
print(f"✓ Image Classification Model: Created")
print(f"\nAll models saved in 'models/' directory")
print("\nYou can now run: streamlit run app_simple.py")
print("=" * 60)
