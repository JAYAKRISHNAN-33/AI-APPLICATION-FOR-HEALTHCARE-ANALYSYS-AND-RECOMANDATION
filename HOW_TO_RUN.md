# 🚀 HOW TO RUN YOUR PROJECT

## ⚡ QUICK START (No Model Training Required)

### STEP 1: Run Backend

Open **Command Prompt** or **Terminal** in the Healthcare folder and run:

```bash
# Install minimal dependencies
pip install fastapi uvicorn pydantic

# Run backend
python backend/api/simple_main.py
```

**OR** simply double-click: `run_backend.bat`

✅ Backend will start at: **http://localhost:8000**  
✅ API Docs at: **http://localhost:8000/docs**

---

### STEP 2: Test Backend (Optional)

Open a **new terminal** and test:

```bash
curl http://localhost:8000/health
```

Or open browser: **http://localhost:8000**

---

### STEP 3: Run Frontend (Streamlit)

Open **another Command Prompt/Terminal** and run:

```bash
# Install streamlit
pip install streamlit

# Run frontend
streamlit run app.py
```

✅ Frontend will open at: **http://localhost:8501**

---

## 📝 WHAT'S RUNNING

### Backend (Port 8000):
- ✅ FastAPI server
- ✅ REST API endpoints
- ✅ Rule-based predictions (works without ML models)
- ✅ Swagger docs at /docs

### Frontend (Port 8501):
- ✅ Streamlit web interface
- ✅ Symptom selection
- ✅ Patient information form
- ✅ Real-time predictions

---

## 🧪 TEST THE SYSTEM

1. Open frontend: **http://localhost:8501**
2. Select symptoms (e.g., Fever, Cough, Headache)
3. Enter age: 30, Gender: Male
4. Click "Analyze Symptoms"
5. View predictions and recommendations!

---

## 🔧 TROUBLESHOOTING

### Backend won't start?
```bash
pip install --upgrade fastapi uvicorn pydantic
```

### Frontend won't start?
```bash
pip install --upgrade streamlit
```

### Port already in use?
- Close other applications using ports 8000 or 8501
- Or change port in the code

---

## 📦 FULL INSTALLATION (For ML Models)

If you want to train actual Deep Learning models:

```bash
# Install all dependencies
pip install tensorflow numpy pandas scikit-learn matplotlib seaborn

# Train models
python backend/ml_models/train_disease_model.py
python backend/ml_models/train_risk_model.py

# Run with trained models
python backend/api/main.py
```

---

## ✅ CURRENT STATUS

- ✅ Backend: Simple rule-based system (works immediately)
- ✅ Frontend: Streamlit interface (works immediately)
- ⏳ ML Models: Optional (train later for better accuracy)

---

## 🎯 NEXT STEPS

1. **Run backend** → `python backend/api/simple_main.py`
2. **Run frontend** → `streamlit run app.py`
3. **Test the system** → Open http://localhost:8501
4. **Later**: Train ML models for better predictions

---

**Your project is ready to run! 🚀**
