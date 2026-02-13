import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle
import os

class DiseasePredictionModel:
    def __init__(self, input_dim, num_classes):
        self.input_dim = input_dim
        self.num_classes = num_classes
        self.model = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        
    def build_model(self):
        """Build deep neural network for disease prediction"""
        model = Sequential([
            Dense(128, activation='relu', input_shape=(self.input_dim,)),
            BatchNormalization(),
            Dropout(0.3),
            
            Dense(256, activation='relu'),
            BatchNormalization(),
            Dropout(0.4),
            
            Dense(128, activation='relu'),
            BatchNormalization(),
            Dropout(0.3),
            
            Dense(64, activation='relu'),
            Dropout(0.2),
            
            Dense(self.num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def train(self, X_train, y_train, X_val, y_val, epochs=100, batch_size=32):
        """Train the model with early stopping"""
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True),
            ModelCheckpoint('../../models/disease_model_best.h5', save_best_only=True)
        ]
        
        history = self.model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=epochs,
            batch_size=batch_size,
            callbacks=callbacks,
            verbose=1
        )
        
        return history
    
    def predict(self, X, top_k=3):
        """Predict top k diseases with probabilities"""
        predictions = self.model.predict(X)
        top_indices = np.argsort(predictions[0])[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            disease = self.label_encoder.inverse_transform([idx])[0]
            probability = predictions[0][idx] * 100
            results.append({'disease': disease, 'probability': probability})
        
        return results
    
    def save_model(self, model_path='../../models/disease_model.h5'):
        """Save model and preprocessors"""
        self.model.save(model_path)
        
        with open('../../models/scaler.pkl', 'wb') as f:
            pickle.dump(self.scaler, f)
        
        with open('../../models/label_encoder.pkl', 'wb') as f:
            pickle.dump(self.label_encoder, f)
    
    def load_model(self, model_path='../../models/disease_model.h5'):
        """Load trained model and preprocessors"""
        self.model = tf.keras.models.load_model(model_path)
        
        with open('../../models/scaler.pkl', 'rb') as f:
            self.scaler = pickle.load(f)
        
        with open('../../models/label_encoder.pkl', 'rb') as f:
            self.label_encoder = pickle.load(f)


def create_sample_dataset():
    """Create sample symptom-disease dataset for demonstration"""
    symptoms = ['fever', 'cough', 'fatigue', 'difficulty_breathing', 'headache', 
                'body_pain', 'sore_throat', 'runny_nose', 'nausea', 'vomiting',
                'diarrhea', 'chest_pain', 'loss_of_taste', 'loss_of_smell', 'rash']
    
    diseases = ['Common Cold', 'Flu', 'COVID-19', 'Malaria', 'Typhoid', 
                'Dengue', 'Pneumonia', 'Gastroenteritis', 'Migraine', 'Allergy']
    
    # Generate synthetic data (replace with real dataset)
    np.random.seed(42)
    n_samples = 5000
    
    data = []
    for _ in range(n_samples):
        symptom_vector = np.random.randint(0, 2, len(symptoms))
        disease = np.random.choice(diseases)
        data.append(list(symptom_vector) + [disease])
    
    df = pd.DataFrame(data, columns=symptoms + ['disease'])
    return df, symptoms


if __name__ == "__main__":
    # Create sample dataset
    print("Creating dataset...")
    df, symptom_columns = create_sample_dataset()
    
    # Prepare data
    X = df[symptom_columns].values
    y = df['disease'].values
    
    # Initialize model
    model_trainer = DiseasePredictionModel(input_dim=len(symptom_columns), num_classes=len(np.unique(y)))
    
    # Encode labels
    y_encoded = model_trainer.label_encoder.fit_transform(y)
    
    # Scale features
    X_scaled = model_trainer.scaler.fit_transform(X)
    
    # Split data
    X_train, X_val, y_train, y_val = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)
    
    # Build and train model
    print("\nBuilding model...")
    model_trainer.build_model()
    print(model_trainer.model.summary())
    
    print("\nTraining model...")
    history = model_trainer.train(X_train, y_train, X_val, y_val)
    
    # Evaluate
    val_loss, val_acc = model_trainer.model.evaluate(X_val, y_val)
    print(f"\nValidation Accuracy: {val_acc*100:.2f}%")
    
    # Save model
    print("\nSaving model...")
    model_trainer.save_model()
    print("Model saved successfully!")
