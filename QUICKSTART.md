# 🚀 Quick Start Guide

## Get Started in 5 Minutes!

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train Models (with sample data)
```bash
# Train disease prediction model
python backend/ml_models/train_disease_model.py

# Train risk assessment model
python backend/ml_models/train_risk_model.py
```

This will take 5-10 minutes and create models in the `models/` folder.

### Step 3: Run the Application
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

### Step 4: Test the System
1. Select some symptoms (e.g., Fever, Cough, Headache)
2. Enter patient details (Age: 30, Gender: Male)
3. Click "Analyze Symptoms"
4. View predictions and recommendations!

---

## Alternative: Run API Backend

### Start FastAPI Server
```bash
python backend/api/main.py
```

### Test API
```bash
curl http://localhost:8000/health
```

### View API Documentation
Open: `http://localhost:8000/docs`

---

## Next Steps

1. ✅ Replace sample data with real datasets (see IMPLEMENTATION_GUIDE.md)
2. ✅ Train image classification model (optional)
3. ✅ Customize symptoms and diseases for your use case
4. ✅ Deploy to cloud (AWS, Heroku, etc.)

---

## Need Help?

- Read: `IMPLEMENTATION_GUIDE.md` for detailed instructions
- Check: `README.md` for project overview
- Review: Code comments in each file

---

## Project Structure
```
Healthcare/
├── app.py                    # Main Streamlit application
├── backend/
│   ├── api/main.py          # FastAPI backend
│   └── ml_models/           # Model training scripts
├── models/                   # Saved trained models
├── data/                     # Datasets
└── frontend/                 # React frontend (optional)
```

---

**You're all set! Start building! 💪**
