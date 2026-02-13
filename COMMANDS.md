# 🚀 COMMANDS TO RUN JK HEALTHCARE APPLICATION

## ⚡ EASIEST WAY (One Click)

**Double-click this file:**
```
RUN_APP.bat
```

---

## 💻 MANUAL COMMANDS

### Step 1: Open Command Prompt
- Press `Windows + R`
- Type `cmd`
- Press Enter

### Step 2: Navigate to Project Folder
```bash
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare
```

### Step 3: Run the Application
```bash
streamlit run app_simple.py
```

---

## 🌐 ACCESS THE APPLICATION

Once running, open your browser and go to:
```
http://localhost:8501
```

---

## 🛑 TO STOP THE APPLICATION

- Go to Command Prompt window
- Press `Ctrl + C`
- Or close the Command Prompt window

---

## 📋 COMPLETE SETUP (First Time Only)

If you haven't installed dependencies yet:

```bash
# 1. Navigate to project folder
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare

# 2. Install required packages
pip install streamlit numpy pandas pickle-mixin

# 3. Prepare models (if not done)
python prepare_models.py

# 4. Run the application
streamlit run app_simple.py
```

---

## 🔧 TROUBLESHOOTING COMMANDS

### If streamlit is not recognized:
```bash
pip install streamlit
```

### If port 8501 is already in use:
```bash
streamlit run app_simple.py --server.port 8502
```
Then open: `http://localhost:8502`

### To check if Python is installed:
```bash
python --version
```

### To check if Streamlit is installed:
```bash
streamlit --version
```

### To upgrade Streamlit:
```bash
pip install --upgrade streamlit
```

---

## 📱 QUICK REFERENCE

| Action | Command |
|--------|---------|
| Run App | `streamlit run app_simple.py` |
| Stop App | `Ctrl + C` |
| Check Status | Open `http://localhost:8501` |
| Restart App | Stop (Ctrl+C) then run again |
| Change Port | `streamlit run app_simple.py --server.port 8502` |

---

## 🎯 FOR DEMO/PRESENTATION

### Before Demo:
```bash
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare
streamlit run app_simple.py
```

### During Demo:
- Open browser: `http://localhost:8501`
- Navigate using top buttons (Home, Analysis, Chat, About)
- Show features

### After Demo:
- Press `Ctrl + C` in Command Prompt
- Close browser

---

## ✅ VERIFICATION CHECKLIST

Before running, make sure:
- [ ] You're in the Healthcare folder
- [ ] Python is installed (`python --version`)
- [ ] Streamlit is installed (`streamlit --version`)
- [ ] Models are prepared (run `python prepare_models.py`)

---

## 🆘 EMERGENCY COMMANDS

If nothing works, try this sequence:

```bash
# 1. Check Python
python --version

# 2. Install/Upgrade Streamlit
pip install --upgrade streamlit

# 3. Navigate to folder
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare

# 4. Prepare models
python prepare_models.py

# 5. Run app
streamlit run app_simple.py
```

---

## 📞 COMMON ISSUES & FIXES

### Issue: "streamlit is not recognized"
**Fix:**
```bash
pip install streamlit
```

### Issue: "No module named 'streamlit'"
**Fix:**
```bash
pip install streamlit
```

### Issue: "Address already in use"
**Fix:**
```bash
streamlit run app_simple.py --server.port 8502
```

### Issue: App doesn't open in browser
**Fix:**
- Manually open browser
- Go to `http://localhost:8501`

---

## 🎓 FOR YOUR PROJECT SUBMISSION

**Command to include in documentation:**
```bash
streamlit run app_simple.py
```

**Access URL:**
```
http://localhost:8501
```

---

**YOU'RE READY! Just run: `streamlit run app_simple.py` 🚀**
