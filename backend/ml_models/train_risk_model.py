import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense, Dropout, Concatenate, BatchNormalization
import numpy as np
import pickle

class RiskAssessmentModel:
    def __init__(self, symptom_dim, patient_dim, num_risk_levels=3):
        self.symptom_dim = symptom_dim
        self.patient_dim = patient_dim
        self.num_risk_levels = num_risk_levels  # Low, Moderate, High
        self.model = None
        
    def build_model(self):
        """Build multi-input neural network for risk assessment"""
        # Symptom input branch
        symptom_input = Input(shape=(self.symptom_dim,), name='symptom_input')
        x1 = Dense(64, activation='relu')(symptom_input)
        x1 = BatchNormalization()(x1)
        x1 = Dropout(0.3)(x1)
        x1 = Dense(32, activation='relu')(x1)
        
        # Patient data input branch (age, gender, medical history)
        patient_input = Input(shape=(self.patient_dim,), name='patient_input')
        x2 = Dense(32, activation='relu')(patient_input)
        x2 = BatchNormalization()(x2)
        x2 = Dropout(0.2)(x2)
        x2 = Dense(16, activation='relu')(x2)
        
        # Combine branches
        combined = Concatenate()([x1, x2])
        
        # Final layers
        x = Dense(64, activation='relu')(combined)
        x = Dropout(0.3)(x)
        x = Dense(32, activation='relu')(x)
        output = Dense(self.num_risk_levels, activation='softmax', name='risk_output')(x)
        
        self.model = Model(inputs=[symptom_input, patient_input], outputs=output)
        
        self.model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return self.model
    
    def train(self, symptom_data, patient_data, risk_labels, epochs=50, batch_size=32, validation_split=0.2):
        """Train the risk assessment model"""
        history = self.model.fit(
            [symptom_data, patient_data],
            risk_labels,
            epochs=epochs,
            batch_size=batch_size,
            validation_split=validation_split,
            verbose=1
        )
        return history
    
    def predict_risk(self, symptoms, patient_data):
        """Predict risk level"""
        prediction = self.model.predict([symptoms, patient_data])
        risk_levels = ['Low Risk', 'Moderate Risk', 'High Risk']
        
        risk_idx = np.argmax(prediction[0])
        confidence = prediction[0][risk_idx] * 100
        
        return {
            'risk_level': risk_levels[risk_idx],
            'confidence': confidence,
            'probabilities': {
                'low': prediction[0][0] * 100,
                'moderate': prediction[0][1] * 100,
                'high': prediction[0][2] * 100
            }
        }
    
    def get_recommendation(self, risk_level):
        """Get action recommendation based on risk level"""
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
        return recommendations.get(risk_level, recommendations['Moderate Risk'])
    
    def save_model(self, model_path='../../models/risk_model.h5'):
        """Save trained model"""
        self.model.save(model_path)
    
    def load_model(self, model_path='../../models/risk_model.h5'):
        """Load trained model"""
        self.model = tf.keras.models.load_model(model_path)


def create_sample_risk_data():
    """Create sample data for risk assessment training"""
    np.random.seed(42)
    n_samples = 3000
    
    # Symptom features (15 symptoms)
    symptom_data = np.random.randint(0, 2, (n_samples, 15))
    
    # Patient features: [age_normalized, gender, has_chronic_disease, has_allergies]
    patient_data = np.random.rand(n_samples, 4)
    patient_data[:, 0] = np.random.randint(1, 90, n_samples) / 100  # Age normalized
    patient_data[:, 1] = np.random.randint(0, 2, n_samples)  # Gender
    patient_data[:, 2] = np.random.randint(0, 2, n_samples)  # Chronic disease
    patient_data[:, 3] = np.random.randint(0, 2, n_samples)  # Allergies
    
    # Risk labels: 0=Low, 1=Moderate, 2=High
    risk_labels = np.random.randint(0, 3, n_samples)
    
    return symptom_data, patient_data, risk_labels


if __name__ == "__main__":
    print("Risk Assessment Model Training")
    print("=" * 50)
    
    # Create sample data
    print("\nGenerating sample data...")
    symptom_data, patient_data, risk_labels = create_sample_risk_data()
    
    # Initialize model
    risk_model = RiskAssessmentModel(symptom_dim=15, patient_dim=4)
    
    # Build model
    print("\nBuilding model...")
    model = risk_model.build_model()
    print(model.summary())
    
    # Train model
    print("\nTraining model...")
    history = risk_model.train(symptom_data, patient_data, risk_labels, epochs=30)
    
    # Test prediction
    print("\nTesting prediction...")
    test_symptoms = np.array([[1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1]])
    test_patient = np.array([[0.45, 1, 0, 1]])  # 45 years old, male, no chronic disease, has allergies
    
    result = risk_model.predict_risk(test_symptoms, test_patient)
    print(f"\nRisk Level: {result['risk_level']}")
    print(f"Confidence: {result['confidence']:.2f}%")
    print(f"Probabilities: {result['probabilities']}")
    
    recommendation = risk_model.get_recommendation(result['risk_level'])
    print(f"\nRecommendation: {recommendation['action']}")
    print(f"Advice: {recommendation['advice']}")
    
    # Save model
    print("\nSaving model...")
    risk_model.save_model()
    print("Model saved successfully!")
