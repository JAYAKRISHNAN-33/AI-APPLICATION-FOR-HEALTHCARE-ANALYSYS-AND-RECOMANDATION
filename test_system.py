"""
Test script to verify project setup and functionality
Run this after training models to ensure everything works
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import tensorflow as tf
        print(f"✓ TensorFlow {tf.__version__}")
        
        import numpy as np
        print(f"✓ NumPy {np.__version__}")
        
        import pandas as pd
        print(f"✓ Pandas {pd.__version__}")
        
        import sklearn
        print(f"✓ Scikit-learn {sklearn.__version__}")
        
        import fastapi
        print(f"✓ FastAPI {fastapi.__version__}")
        
        import streamlit
        print(f"✓ Streamlit {streamlit.__version__}")
        
        print("\n✅ All imports successful!\n")
        return True
    except ImportError as e:
        print(f"\n❌ Import error: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def test_directory_structure():
    """Test if all required directories exist"""
    print("Testing directory structure...")
    
    required_dirs = [
        'backend',
        'backend/api',
        'backend/ml_models',
        'frontend',
        'frontend/src',
        'models',
        'data',
        'data/raw',
        'data/processed',
        'notebooks'
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path}")
        else:
            print(f"✗ {dir_path} - MISSING")
            all_exist = False
    
    if all_exist:
        print("\n✅ All directories exist!\n")
    else:
        print("\n❌ Some directories are missing\n")
    
    return all_exist

def test_models():
    """Test if models are trained and saved"""
    print("Testing models...")
    
    model_files = [
        'models/disease_model.h5',
        'models/scaler.pkl',
        'models/label_encoder.pkl',
        'models/risk_model.h5'
    ]
    
    all_exist = True
    for model_file in model_files:
        if os.path.exists(model_file):
            print(f"✓ {model_file}")
        else:
            print(f"✗ {model_file} - NOT TRAINED")
            all_exist = False
    
    if all_exist:
        print("\n✅ All models are trained!\n")
    else:
        print("\n⚠️  Some models need to be trained")
        print("Run: python backend/ml_models/train_disease_model.py")
        print("Run: python backend/ml_models/train_risk_model.py\n")
    
    return all_exist

def test_model_loading():
    """Test if models can be loaded"""
    print("Testing model loading...")
    
    try:
        import tensorflow as tf
        import pickle
        
        # Try loading disease model
        disease_model = tf.keras.models.load_model('models/disease_model.h5')
        print("✓ Disease model loaded")
        
        with open('models/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        print("✓ Scaler loaded")
        
        with open('models/label_encoder.pkl', 'rb') as f:
            label_encoder = pickle.load(f)
        print("✓ Label encoder loaded")
        
        # Try loading risk model
        risk_model = tf.keras.models.load_model('models/risk_model.h5')
        print("✓ Risk model loaded")
        
        print("\n✅ All models loaded successfully!\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Error loading models: {e}\n")
        return False

def test_prediction():
    """Test if prediction works"""
    print("Testing prediction...")
    
    try:
        import tensorflow as tf
        import pickle
        import numpy as np
        
        # Load models
        disease_model = tf.keras.models.load_model('models/disease_model.h5')
        with open('models/scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('models/label_encoder.pkl', 'rb') as f:
            label_encoder = pickle.load(f)
        
        # Test prediction
        test_symptoms = np.array([[1, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0]])
        test_scaled = scaler.transform(test_symptoms)
        predictions = disease_model.predict(test_scaled, verbose=0)
        
        top_3 = np.argsort(predictions[0])[-3:][::-1]
        
        print("\nTest Prediction Results:")
        for idx in top_3:
            disease = label_encoder.inverse_transform([idx])[0]
            prob = predictions[0][idx] * 100
            print(f"  {disease}: {prob:.2f}%")
        
        print("\n✅ Prediction test successful!\n")
        return True
        
    except Exception as e:
        print(f"\n❌ Prediction test failed: {e}\n")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("AI RURAL HEALTHCARE ASSISTANT - SYSTEM TEST")
    print("=" * 60)
    print()
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Directory Structure", test_directory_structure()))
    results.append(("Models Exist", test_models()))
    
    # Only test loading and prediction if models exist
    if results[-1][1]:
        results.append(("Model Loading", test_model_loading()))
        if results[-1][1]:
            results.append(("Prediction", test_prediction()))
    
    # Summary
    print("=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    print()
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("🎉 All tests passed! Your system is ready to use.")
        print("\nNext steps:")
        print("1. Run: streamlit run app.py")
        print("2. Or run: python backend/api/main.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Train models: python backend/ml_models/train_disease_model.py")
        print("3. Train risk model: python backend/ml_models/train_risk_model.py")
    
    print()

if __name__ == "__main__":
    main()
