import streamlit as st
import numpy as np
import tensorflow as tf
import pickle
import cv2
from PIL import Image
import sys
import os

# Page config
st.set_page_config(
    page_title="AI Rural Healthcare Assistant",
    page_icon="🏥",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        margin-top: 2rem;
    }
    .risk-low {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #28a745;
    }
    .risk-moderate {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #ffc107;
    }
    .risk-high {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #dc3545;
    }
    </style>
""", unsafe_allow_html=True)

# Symptoms list
SYMPTOMS = ['Fever', 'Cough', 'Fatigue', 'Difficulty Breathing', 'Headache', 
            'Body Pain', 'Sore Throat', 'Runny Nose', 'Nausea', 'Vomiting',
            'Diarrhea', 'Chest Pain', 'Loss of Taste', 'Loss of Smell', 'Rash']

@st.cache_resource
def load_models():
    """Load all trained models"""
    try:
        disease_model = tf.keras.models.load_model('models/disease_model.h5')
        with open('models/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('models/label_encoder.pkl', 'rb') as f:
            label_encoder = pickle.load(f)
        
        risk_model = tf.keras.models.load_model('models/risk_model.h5')
        
        try:
            image_model = tf.keras.models.load_model('models/image_model.h5')
        except:
            image_model = None
        
        return disease_model, scaler, label_encoder, risk_model, image_model
    except Exception as e:
        st.error(f"Error loading models: {e}")
        st.info("Please train the models first by running the training scripts.")
        return None, None, None, None, None

def main():
    # Header
    st.markdown('<h1 class="main-header">🏥 AI Rural Healthcare Assistant</h1>', unsafe_allow_html=True)
    st.markdown("### Deep Learning Based Disease Prediction and Risk Assessment")
    
    # Load models
    disease_model, scaler, label_encoder, risk_model, image_model = load_models()
    
    if disease_model is None:
        st.warning("⚠️ Models not loaded. Please train the models first.")
        st.code("python backend/ml_models/train_disease_model.py")
        st.code("python backend/ml_models/train_risk_model.py")
        return
    
    # Sidebar
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Select Service", 
                           ["Symptom Analysis", "Medical Image Analysis", "About"])
    
    if page == "Symptom Analysis":
        symptom_analysis_page(disease_model, scaler, label_encoder, risk_model)
    elif page == "Medical Image Analysis":
        image_analysis_page(image_model)
    else:
        about_page()

def symptom_analysis_page(disease_model, scaler, label_encoder, risk_model):
    st.markdown('<h2 class="sub-header">📋 Symptom-Based Disease Prediction</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Patient Information")
        age = st.number_input("Age", min_value=1, max_value=120, value=30)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        has_chronic = st.checkbox("Has Chronic Disease")
        has_allergies = st.checkbox("Has Known Allergies")
        
    with col2:
        st.subheader("Select Symptoms")
        selected_symptoms = []
        
        # Create 3 columns for symptoms
        cols = st.columns(3)
        for idx, symptom in enumerate(SYMPTOMS):
            with cols[idx % 3]:
                if st.checkbox(symptom, key=f"symptom_{idx}"):
                    selected_symptoms.append(symptom.lower().replace(' ', '_'))
    
    if st.button("🔍 Analyze Symptoms", type="primary"):
        if not selected_symptoms:
            st.warning("Please select at least one symptom.")
            return
        
        with st.spinner("Analyzing..."):
            # Prepare symptom vector
            symptom_vector = [1 if s in selected_symptoms else 0 
                            for s in [s.lower().replace(' ', '_') for s in SYMPTOMS]]
            symptom_array = np.array([symptom_vector])
            symptom_scaled = scaler.transform(symptom_array)
            
            # Predict diseases
            predictions = disease_model.predict(symptom_scaled, verbose=0)
            top_indices = np.argsort(predictions[0])[-3:][::-1]
            
            # Prepare patient data
            age_norm = age / 100
            gender_enc = 1 if gender == "Male" else 0
            patient_data = np.array([[age_norm, gender_enc, 
                                     1 if has_chronic else 0, 
                                     1 if has_allergies else 0]])
            
            # Predict risk
            risk_pred = risk_model.predict([symptom_scaled, patient_data], verbose=0)
            risk_levels = ['Low Risk', 'Moderate Risk', 'High Risk']
            risk_idx = np.argmax(risk_pred[0])
            risk_level = risk_levels[risk_idx]
            
            # Display results
            st.markdown("---")
            st.markdown('<h3 class="sub-header">📊 Analysis Results</h3>', unsafe_allow_html=True)
            
            # Disease predictions
            st.subheader("Possible Diseases")
            for idx in top_indices:
                disease = label_encoder.inverse_transform([idx])[0]
                prob = predictions[0][idx] * 100
                st.metric(disease, f"{prob:.1f}%")
            
            # Risk assessment
            st.subheader("Risk Assessment")
            risk_class = "risk-low" if "Low" in risk_level else "risk-moderate" if "Moderate" in risk_level else "risk-high"
            
            st.markdown(f'<div class="{risk_class}">', unsafe_allow_html=True)
            st.markdown(f"**Risk Level:** {risk_level}")
            st.markdown(f"**Confidence:** {risk_pred[0][risk_idx]*100:.1f}%")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Recommendations
            st.subheader("Recommendations")
            recommendations = {
                'Low Risk': ("🏠 Home Care", "Monitor symptoms, rest well, stay hydrated. Consult doctor if symptoms worsen."),
                'Moderate Risk': ("🏥 Visit Primary Health Center", "Seek medical consultation within 24 hours. Keep monitoring vital signs."),
                'High Risk': ("🚨 Emergency Medical Attention", "Seek immediate medical help. Visit nearest hospital emergency department.")
            }
            
            action, advice = recommendations[risk_level]
            st.info(f"**Action:** {action}\n\n**Advice:** {advice}")

def image_analysis_page(image_model):
    st.markdown('<h2 class="sub-header">🖼️ Medical Image Analysis</h2>', unsafe_allow_html=True)
    
    if image_model is None:
        st.warning("Image analysis model not available. Train the model first.")
        st.code("python backend/ml_models/train_image_model.py")
        return
    
    st.info("Upload a medical image (skin condition, X-ray, etc.) for AI analysis")
    
    uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Uploaded Image")
            st.image(image, use_column_width=True)
        
        with col2:
            if st.button("🔬 Analyze Image", type="primary"):
                with st.spinner("Analyzing image..."):
                    # Preprocess
                    img = np.array(image)
                    img = cv2.resize(img, (224, 224))
                    img = img / 255.0
                    img = np.expand_dims(img, axis=0)
                    
                    # Predict
                    predictions = image_model.predict(img, verbose=0)
                    
                    classes = ['Normal', 'Condition 1', 'Condition 2', 'Condition 3']
                    pred_class = np.argmax(predictions[0])
                    confidence = predictions[0][pred_class] * 100
                    
                    st.subheader("Analysis Results")
                    st.metric("Predicted Condition", classes[pred_class] if pred_class < len(classes) else "Unknown")
                    st.metric("Confidence", f"{confidence:.1f}%")
                    
                    st.info("⚠️ This is an AI prediction. Please consult a medical professional for accurate diagnosis.")

def about_page():
    st.markdown('<h2 class="sub-header">ℹ️ About This Project</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    ### AI Rural Healthcare Assistant
    
    This is a **Deep Learning based healthcare system** designed for rural and low-resource settings.
    
    #### 🎯 Key Features:
    - **Symptom-Based Disease Prediction**: Neural network model for multi-class disease classification
    - **Risk Assessment**: Evaluates severity and suggests appropriate action
    - **Medical Image Analysis**: CNN-based analysis of medical images
    - **Explainable AI**: Transparent predictions with confidence scores
    - **Offline Capability**: Works without internet connectivity
    
    #### 🧠 Technology Stack:
    - **Deep Learning**: TensorFlow, Keras
    - **Backend**: Python, FastAPI
    - **Frontend**: Streamlit
    - **Models**: Neural Networks, CNN, Transfer Learning
    
    #### 📊 Model Architecture:
    1. **Disease Prediction**: Multi-layer Neural Network with Dropout and Batch Normalization
    2. **Image Classification**: MobileNetV2 with Transfer Learning
    3. **Risk Assessment**: Multi-input Neural Network
    
    #### ⚠️ Disclaimer:
    This system is designed to assist healthcare workers and provide preliminary assessments. 
    It should NOT replace professional medical diagnosis and treatment.
    
    ---
    
    **Developed as a Final Year Project**
    
    *For educational and research purposes*
    """)

if __name__ == "__main__":
    main()
