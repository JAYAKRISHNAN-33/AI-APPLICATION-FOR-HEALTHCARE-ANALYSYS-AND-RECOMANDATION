# 🌐 HOW TO OPEN YOUR PROJECT IN CHROME

## 📝 STEP-BY-STEP GUIDE

### METHOD 1: Using Simple App (No Models Required) ✅ RECOMMENDED

#### Step 1: Open Command Prompt
- Press `Windows + R`
- Type `cmd` and press Enter
- Navigate to your project folder:
```bash
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare
```

#### Step 2: Install Streamlit (One Time Only)
```bash
pip install streamlit
```

#### Step 3: Run the Simple App
```bash
streamlit run app_simple.py
```

#### Step 4: Open in Chrome
- Streamlit will automatically open in your default browser
- If it doesn't open automatically, you'll see a message like:
  ```
  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
  ```
- **Copy** `http://localhost:8501`
- **Open Chrome** and paste the URL in address bar
- Press Enter

---

### METHOD 2: Using Batch File (Even Easier!)

#### Step 1: Double-click this file:
```
run_simple_app.bat
```

#### Step 2: Wait for it to open
- A command window will open
- After a few seconds, Chrome should open automatically
- If not, look for the URL in the command window

#### Step 3: Manual Chrome Open (if needed)
- Open Chrome
- Type in address bar: `http://localhost:8501`
- Press Enter

---

## 🔧 TROUBLESHOOTING

### Problem 1: "streamlit is not recognized"
**Solution:**
```bash
pip install streamlit
```

### Problem 2: Chrome doesn't open automatically
**Solution:**
1. Look at the command window
2. Find the line that says: `Local URL: http://localhost:8501`
3. Open Chrome manually
4. Copy-paste `http://localhost:8501` in address bar

### Problem 3: "Address already in use"
**Solution:**
```bash
streamlit run app_simple.py --server.port 8502
```
Then open: `http://localhost:8502`

### Problem 4: Page shows error
**Solution:**
- Make sure you're using `app_simple.py` (not `app.py`)
- `app_simple.py` works without trained models
- `app.py` requires trained models

---

## 🎯 WHAT YOU'LL SEE

When it opens in Chrome, you'll see:
1. **Title:** AI Rural Healthcare Assistant
2. **Sidebar:** Navigation menu
3. **Main Page:** Symptom selection form
4. **Patient Info:** Age, gender, medical history
5. **Analyze Button:** Click to get predictions

---

## 📱 HOW TO USE

1. **Select Symptoms:** Check boxes for symptoms (e.g., Fever, Cough)
2. **Enter Patient Info:** Age, gender, etc.
3. **Click "Analyze Symptoms"**
4. **View Results:**
   - Top 3 possible diseases
   - Risk level (Low/Moderate/High)
   - Recommendations

---

## ⚡ QUICK COMMANDS

### To Start:
```bash
streamlit run app_simple.py
```

### To Stop:
- Press `Ctrl + C` in the command window
- Or close the command window

### To Restart:
- Stop the app (Ctrl + C)
- Run the command again

---

## 🌐 ACCESSING THE APP

### On Your Computer:
```
http://localhost:8501
```

### On Other Devices (Same Network):
```
http://YOUR_IP_ADDRESS:8501
```
(Find your IP in the command window output)

---

## 📋 CHECKLIST

Before running:
- [ ] Python installed
- [ ] Command Prompt opened
- [ ] In correct folder (Healthcare)
- [ ] Streamlit installed (`pip install streamlit`)
- [ ] Using `app_simple.py` (not `app.py`)

---

## 🎬 COMPLETE EXAMPLE

```bash
# 1. Open Command Prompt
# Press Windows + R, type cmd, press Enter

# 2. Go to project folder
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare

# 3. Install streamlit (first time only)
pip install streamlit

# 4. Run the app
streamlit run app_simple.py

# 5. Open Chrome and go to:
# http://localhost:8501
```

---

## 💡 PRO TIPS

1. **Bookmark the URL:** Save `http://localhost:8501` in Chrome bookmarks
2. **Keep Command Window Open:** Don't close it while using the app
3. **Refresh Page:** Press F5 in Chrome if something doesn't load
4. **Check Port:** Make sure nothing else is using port 8501

---

## 🆘 STILL NOT WORKING?

### Check if Streamlit is running:
1. Look at command window
2. Should see: "You can now view your Streamlit app in your browser"
3. Should see: "Local URL: http://localhost:8501"

### If you see errors:
1. Take a screenshot of the error
2. Check if Python is installed: `python --version`
3. Check if Streamlit is installed: `streamlit --version`
4. Reinstall Streamlit: `pip install --upgrade streamlit`

---

## ✅ SUCCESS INDICATORS

You'll know it's working when:
- ✅ Command window shows "You can now view your Streamlit app"
- ✅ Chrome opens automatically OR you can open it manually
- ✅ You see the AI Healthcare Assistant interface
- ✅ You can select symptoms and click analyze

---

**Your app is ready! Just run: `streamlit run app_simple.py` and open Chrome to http://localhost:8501** 🚀
