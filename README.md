# AI Rural Healthcare Assistant

## Deep Learning Based Disease Prediction and Risk Assessment System

### 🎯 Project Overview
An AI-powered healthcare assistant designed for rural and low-resource settings that predicts diseases from symptoms, analyzes medical images, and assesses risk levels using deep learning.

### 🧠 Key Features
- **Symptom-Based Disease Prediction**: Neural network model for multi-class disease classification
- **Medical Image Analysis**: CNN-based skin disease and X-ray analysis
- **Risk Level Assessment**: Severity prediction (Low/Moderate/High)
- **Explainable AI**: SHAP integration for model interpretability
- **Offline Capability**: Works without internet connectivity
- **Multi-language Support**: Voice input in regional languages

### 🏗️ System Architecture
```
Input → Deep Learning Models → Risk Assessment → Recommendations
```

### 📊 Models Implemented
1. **Disease Prediction Model**: Fully Connected Neural Network
2. **Image Classification Model**: CNN with Transfer Learning (MobileNetV2)
3. **Risk Assessment Model**: Multi-input Neural Network

### 🛠️ Tech Stack
- **Backend**: Python, TensorFlow, FastAPI
- **Frontend**: React.js
- **Database**: MongoDB
- **Deployment**: Docker, Streamlit

### 📁 Project Structure
```
AI-Rural-Healthcare/
├── data/
│   ├── raw/              # Raw datasets
│   └── processed/        # Preprocessed data
├── models/               # Saved trained models
├── backend/
│   ├── api/             # FastAPI endpoints
│   └── ml_models/       # Model training scripts
├── frontend/
│   ├── src/             # React components
│   └── public/          # Static files
├── notebooks/           # Jupyter notebooks for experiments
└── app.py              # Main Streamlit application
```

### 🚀 Quick Start

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2. Train Models
```bash
python backend/ml_models/train_disease_model.py
python backend/ml_models/train_image_model.py
```

#### 3. Run Application
```bash
# Streamlit App
streamlit run app.py

# Or FastAPI Backend
uvicorn backend.api.main:app --reload
```

### 📈 Model Performance
- Disease Prediction Accuracy: ~85-90%
- Image Classification Accuracy: ~88-92%
- Risk Assessment F1-Score: ~0.87

### 🎓 Academic Details
- **Domain**: Healthcare AI, Deep Learning
- **Use Case**: Rural Healthcare Support
- **Impact**: Early disease detection in underserved areas

### 👥 Contributors
- [Your Name] - Final Year Project

### 📄 License
MIT License
