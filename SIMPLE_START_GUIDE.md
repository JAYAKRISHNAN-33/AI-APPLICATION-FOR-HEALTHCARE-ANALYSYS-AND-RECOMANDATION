# 🚀 OPEN YOUR PROJECT - SUPER SIMPLE GUIDE

## ⚡ FASTEST WAY (3 Steps)

### Step 1: Double-Click This File
```
📁 run_simple_app.bat
```
(It's in your Healthcare folder)

### Step 2: Wait 10 Seconds
You'll see a black window (Command Prompt) open

### Step 3: Chrome Opens Automatically!
- If Chrome doesn't open, manually open Chrome
- Type: `localhost:8501`
- Press Enter

**DONE! 🎉**

---

## 🖥️ MANUAL WAY (If Double-Click Doesn't Work)

### Step 1: Open Command Prompt
- Press `Windows Key + R`
- Type: `cmd`
- Press Enter

### Step 2: Go to Your Project Folder
Copy and paste this command:
```bash
cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare
```
Press Enter

### Step 3: Run This Command
```bash
streamlit run app_simple.py
```
Press Enter

### Step 4: Open Chrome
- Open Google Chrome
- In the address bar, type: `localhost:8501`
- Press Enter

**DONE! 🎉**

---

## 📺 WHAT YOU'LL SEE

### In Command Prompt:
```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

### In Chrome:
```
🏥 AI Rural Healthcare Assistant
Deep Learning Based Disease Prediction and Risk Assessment

[Symptom selection interface]
```

---

## ❌ IF IT DOESN'T WORK

### Error: "streamlit is not recognized"
**Fix:**
```bash
pip install streamlit
```
Then try again

### Error: "Address already in use"
**Fix:** Close any other programs using port 8501, or use:
```bash
streamlit run app_simple.py --server.port 8502
```
Then open: `localhost:8502`

### Chrome doesn't open
**Fix:** 
1. Look at the black command window
2. Find the line: `Local URL: http://localhost:8501`
3. Open Chrome manually
4. Type `localhost:8501` in address bar

---

## 🎯 TESTING YOUR APP

Once it opens in Chrome:

1. ✅ Select some symptoms (check the boxes)
   - Example: Fever, Cough, Headache

2. ✅ Enter patient details
   - Age: 30
   - Gender: Male

3. ✅ Click "🔍 Analyze Symptoms"

4. ✅ See the results:
   - Top 3 diseases with percentages
   - Risk level (Low/Moderate/High)
   - Recommendations

---

## 🔄 TO RESTART THE APP

1. Go to Command Prompt window
2. Press `Ctrl + C`
3. Type: `streamlit run app_simple.py`
4. Press Enter

---

## 🛑 TO STOP THE APP

1. Go to Command Prompt window
2. Press `Ctrl + C`
3. Close the window

---

## 📱 ACCESS FROM PHONE (Same WiFi)

1. Look at Command Prompt
2. Find: `Network URL: http://192.168.x.x:8501`
3. Open that URL on your phone's browser

---

## ✅ QUICK CHECKLIST

Before you start:
- [ ] You're in the Healthcare folder
- [ ] You have Python installed
- [ ] You have internet (to install streamlit first time)

To run:
- [ ] Double-click `run_simple_app.bat`
- [ ] OR run `streamlit run app_simple.py` in cmd
- [ ] Wait for Chrome to open
- [ ] Go to `localhost:8501` if it doesn't open automatically

---

## 🎓 FOR YOUR DEMO/VIVA

### To Show Your Project:

1. **Before the demo:**
   - Double-click `run_simple_app.bat`
   - Wait for it to load
   - Keep the command window open

2. **During the demo:**
   - Show the Chrome browser with your app
   - Select symptoms
   - Click Analyze
   - Explain the results

3. **After the demo:**
   - Press Ctrl+C in command window
   - Close everything

---

## 💡 REMEMBER

- **Keep command window open** while using the app
- **Don't close** the black window
- **Refresh Chrome** (F5) if something doesn't load
- **Use `app_simple.py`** (works without ML models)
- **Use `app.py`** only after training models

---

## 🆘 EMERGENCY HELP

If nothing works:

1. Open Command Prompt
2. Type: `python --version` (check Python is installed)
3. Type: `pip install streamlit` (install streamlit)
4. Type: `cd C:\Users\MADHAN\OneDrive\Desktop\Healthcare`
5. Type: `streamlit run app_simple.py`
6. Open Chrome: `localhost:8501`

---

**YOU'RE READY! Just double-click `run_simple_app.bat` and you're good to go! 🚀**
