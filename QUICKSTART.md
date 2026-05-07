# 🚀 MegaAI - Quick Start Guide

Get your MegaAI system up and running in 5 minutes!

## 📋 Prerequisites

- Python 3.8 or higher installed
- Modern web browser (Chrome, Firefox, Edge)
- Internet connection (for initial setup)

## ⚡ Quick Setup (3 Steps)

### Step 1: Install Dependencies

**Option A: Using Batch File (Windows)**
```bash
# Double-click this file:
install_dependencies.bat
```

**Option B: Manual Installation**
```bash
# Open Command Prompt in project folder
cd "c:\Users\shahp\Downloads\MegaAI_CodeOnly"

# Install packages
pip install -r requirements_api.txt
```

### Step 2: Start the Backend Server

**Option A: Using Batch File**
```bash
# Double-click this file:
start_megaai.bat
```

**Option B: Manual Start**
```bash
python api_server.py
```

You should see:
```
🤖 MegaAI API Server Starting...
========================================
✓ Health Models: 3 models loaded
✓ Spam Model: loaded
🌐 Server running at: http://localhost:5000
========================================
```

### Step 3: Open the Frontend

**Option A: Interactive Apps**
```bash
# Open in browser:
app.html
```

**Option B: Landing Page**
```bash
# Open in browser:
index.html
```

## 🎯 What Can You Do?

### 1. Health Predictions (app.html)
- **Diabetes Risk**: Enter 8 health parameters
- **BMI Calculator**: Calculate Body Mass Index
- More predictions available in the dashboard

### 2. Finance Tools (app.html)
- **Budget Planner**: Track income vs expenses
- **Investment Calculator**: Calculate returns
- **Loan EMI**: Calculate monthly payments

### 3. Spam Detection (app.html)
- Enter any message text
- Get instant spam/ham classification
- See confidence percentage

### 4. Resume Screening (app.html)
- Upload resume (PDF/DOCX/TXT)
- Extract skills automatically
- Get ATS score (0-100)

## 📊 Testing the API

Run the test script to verify everything works:

```bash
python test_api.py
```

Expected output:
```
🧪 Testing MegaAI API Endpoints
========================================
✓ Health Check: healthy
✓ BMI Calculator: working
✓ Diabetes Prediction: working
✓ Budget Calculator: working
✓ Spam Detection: working
========================================
```

## 🔧 Troubleshooting

### Problem: "Module not found" error
**Solution:**
```bash
pip install -r requirements_api.txt
```

### Problem: "Port 5000 already in use"
**Solution:**
1. Close other applications using port 5000
2. Or edit `api_server.py` and change port:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Problem: "API not responding"
**Solution:**
1. Make sure Flask server is running
2. Check console for errors
3. Verify models exist in folders:
   - `AI Health assitant/saved_models/`
   - `AI-Spam Detection/`

### Problem: Models not loading
**Solution:**
1. Verify model files exist
2. Check file paths in `api_server.py`
3. Make sure pickle/joblib files are not corrupted

## 📱 Using the Application

### Health Prediction Example

1. Open `app.html`
2. Scroll to "Diabetes Prediction"
3. Enter values:
   - Pregnancies: 1
   - Glucose: 120
   - Blood Pressure: 70
   - (etc.)
4. Click "Predict Diabetes Risk"
5. See result: Low Risk or High Risk

### Resume Analysis Example

1. Open `app.html`
2. Scroll to "Resume Screening"
3. Click to upload resume
4. Select PDF/DOCX/TXT file
5. Click "Analyze Resume"
6. See extracted:
   - Name, Email, Phone
   - Skills detected
   - ATS score

## 🎨 Customization

### Change Theme Colors

Edit `styles.css`:
```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

### Add New API Endpoint

1. Edit `api_server.py`:
```python
@app.route('/api/your-endpoint', methods=['POST'])
def your_function():
    # Your code here
    return jsonify({'success': True})
```

2. Edit `api-connector.js`:
```javascript
async function callYourAPI() {
    const result = await callAPI('/your-endpoint', 'POST', data);
    // Handle result
}
```

## 📖 Next Steps

1. **Explore All Features**: Try all modules in the app
2. **Read Documentation**: Check `README_SETUP.md`
3. **View Architecture**: See `ARCHITECTURE.md`
4. **Customize**: Modify colors, add features
5. **Deploy**: Host on cloud platform

## 🆘 Getting Help

### Check Logs
- Backend: Look at terminal where Flask is running
- Frontend: Open browser DevTools (F12) → Console

### Common Issues

**API Connection Error:**
- Ensure backend is running
- Check URL in `api-connector.js`
- Look for CORS errors

**File Upload Fails:**
- Check file size (max 16MB)
- Verify file format (PDF/DOCX/TXT)
- Check upload folder permissions

**Prediction Errors:**
- Verify all fields are filled
- Check number formats
- Ensure models are loaded

## 📚 File Reference

```
Key Files:
├── index.html              ← Landing page
├── app.html                ← Interactive apps (START HERE)
├── api_server.py           ← Backend server
├── api-connector.js        ← Frontend-backend bridge
├── styles.css              ← Styling
└── requirements_api.txt    ← Dependencies

Helper Scripts:
├── install_dependencies.bat ← Install packages
├── start_megaai.bat        ← Start server
└── test_api.py             ← Test API

Documentation:
├── QUICKSTART.md           ← This file
├── README_SETUP.md         ← Detailed setup
└── ARCHITECTURE.md         ← System design
```

## ✅ Checklist

Before using MegaAI, ensure:

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements_api.txt`)
- [ ] Flask server running (`python api_server.py`)
- [ ] Models present in folders
- [ ] Browser opened to `app.html`
- [ ] API responding (check console)

## 🎉 You're Ready!

If you followed all steps, you should now have:
- ✅ Backend API running on port 5000
- ✅ Frontend accessible in browser
- ✅ All models loaded
- ✅ Predictions working

**Enjoy using MegaAI!** 🚀

---

**Need more help?** Check the detailed documentation in `README_SETUP.md`
