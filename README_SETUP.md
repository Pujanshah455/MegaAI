# 🤖 MegaAI - Unified AI System

Complete AI platform with HTML/CSS/JavaScript frontend connected to Python backend.

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Usage Guide](#usage-guide)

## ✨ Features

### Frontend (HTML/CSS/JavaScript)
- Modern, responsive design with dark theme
- Animated background with particles
- Interactive forms for all AI modules
- Real-time API integration
- Beautiful UI with smooth transitions

### Backend (Python Flask API)
- RESTful API endpoints
- ML model integration
- File upload support
- CORS enabled for frontend communication

### AI Modules
1. **Health Assistant**
   - Diabetes prediction
   - Heart disease prediction
   - Parkinson's disease prediction
   - BMI calculator
   - BMR & calorie calculator

2. **Finance Tools**
   - Budget planner
   - Investment calculator
   - Loan EMI calculator

3. **Spam Detection**
   - SMS/message classification
   - Confidence scoring

4. **Resume Screening**
   - Skill extraction
   - ATS scoring
   - Contact information parsing

5. **Other Modules**
   - Stock price predictor
   - Image caption generator
   - Scholar assistant
   - Diet & recipe assistant

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3 (with custom properties)
- Vanilla JavaScript (ES6+)
- Google Fonts (Poppins)

### Backend
- Python 3.8+
- Flask 2.3.0
- Flask-CORS
- NumPy, Pandas
- Scikit-learn
- PyPDF2
- yfinance

## 📦 Installation

### Step 1: Install Python Dependencies

```bash
# Navigate to project directory
cd "c:\Users\shahp\Downloads\MegaAI_CodeOnly"

# Install Flask API requirements
pip install -r requirements_api.txt

# Or install manually:
pip install Flask==2.3.0 Flask-CORS==4.0.0 numpy pandas scikit-learn joblib PyPDF2 python-docx yfinance werkzeug
```

### Step 2: Verify Models Exist

Make sure these model files exist:
```
AI Health assitant/saved_models/
  - diabetes_model.sav
  - heart_disease_model.sav
  - parkinsons_model.sav

AI-Spam Detection/
  - spam_classifier_model.pkl
  - vectorizer.pkl
```

## 🚀 Running the Application

### Option 1: Full Stack (Recommended)

**Terminal 1 - Start Flask API Server:**
```bash
python api_server.py
```

You should see:
```
🤖 MegaAI API Server Starting...
✓ Health Models: 3 models loaded
✓ Spam Model: loaded
🌐 Server running at: http://localhost:5000
```

**Terminal 2 - Open Frontend:**
```bash
# Simply open app.html in your browser
start app.html

# Or for the main landing page:
start index.html
```

### Option 2: Streamlit Dashboard (Original)

```bash
streamlit run MegaAI_dashboard.py
```

## 📁 Project Structure

```
MegaAI_CodeOnly/
├── index.html              # Landing page
├── app.html                # Interactive applications
├── styles.css              # Global styles
├── script.js               # Landing page JS
├── api-connector.js        # API integration JS
├── api_server.py           # Flask backend API
├── requirements_api.txt    # Python dependencies
│
├── AI Health assitant/
│   ├── app.py
│   ├── saved_models/
│   │   ├── diabetes_model.sav
│   │   ├── heart_disease_model.sav
│   │   └── parkinsons_model.sav
│   └── dataset/
│
├── AI Finance Advisor/
│   └── financer_advicer.html
│
├── AI Stock Price Prediction/
│   └── stock_predictor.py
│
├── AI-Spam Detection/
│   ├── spam_classifier_model.pkl
│   └── vectorizer.pkl
│
├── AI-Resume Screening-App/
│   └── app.py
│
├── Image Caption Generator/
│   └── app.py
│
├── scholar_assistant.py
├── diet_recipe_assistant.py
└── MegaAI_dashboard.py
```

## 🔌 API Endpoints

### Health APIs
- `POST /api/health/diabetes` - Predict diabetes risk
- `POST /api/health/heart` - Predict heart disease risk
- `POST /api/health/parkinsons` - Predict Parkinson's disease risk
- `POST /api/health/bmi` - Calculate BMI

### Finance APIs
- `POST /api/finance/budget` - Analyze budget
- `POST /api/finance/investment` - Calculate investment growth
- `POST /api/finance/loan` - Calculate loan EMI

### Utility APIs
- `POST /api/spam/detect` - Detect spam messages
- `POST /api/resume/analyze` - Analyze resume (file upload)
- `GET /api/health` - Health check endpoint

## 📖 Usage Guide

### 1. Health Predictions

**Diabetes Prediction:**
```javascript
// Frontend automatically sends:
{
  "pregnancies": 1,
  "glucose": 120,
  "bloodPressure": 70,
  "skinThickness": 20,
  "insulin": 80,
  "bmi": 25.0,
  "diabetesPedigreeFunction": 0.5,
  "age": 30
}

// Returns:
{
  "success": true,
  "prediction": 0,
  "result": "Low Risk",
  "message": "Low risk of diabetes..."
}
```

### 2. BMI Calculator

Simply enter height and weight, click "Calculate BMI" to get:
- BMI value
- Category (Underweight/Normal/Overweight/Obese)
- Ideal weight range

### 3. Budget Planner

Enter monthly income and expenses to get:
- Total expenses
- Remaining amount
- Savings rate percentage
- AI-generated advice

### 4. Spam Detection

Enter any message text and get instant classification:
- Spam or Ham (Not Spam)
- Confidence percentage

### 5. Resume Screening

Upload resume (PDF/DOCX/TXT) to get:
- Name, email, phone extraction
- Skills detected
- ATS score (0-100)
- Text preview

## 🎨 Customization

### Change API URL
Edit `api-connector.js`:
```javascript
const API_BASE_URL = 'http://your-server:5000/api';
```

### Modify Styles
Edit `styles.css` CSS variables:
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    /* ... more colors */
}
```

## 🐛 Troubleshooting

### API Connection Error
- Make sure Flask server is running: `python api_server.py`
- Check if port 5000 is available
- Look for CORS errors in browser console

### Model Not Found
- Verify model files exist in correct directories
- Check file paths in `api_server.py`

### File Upload Fails
- Check file size (max 16MB)
- Ensure supported format (PDF/DOCX/TXT for resume)

## 🔒 Security Notes

**For Development Only:**
- API runs on localhost
- No authentication implemented
- CORS enabled for all origins
- File uploads saved temporarily

**For Production:**
- Add authentication (JWT, OAuth)
- Implement rate limiting
- Use HTTPS
- Add input validation
- Sanitize file uploads
- Configure CORS properly

## 📝 License

This project is for educational purposes.

## 👨‍💻 Author

Built with ❤️ for MegaAI

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new AI modules
- Improve UI/UX
- Enhance API features
- Fix bugs

## 📞 Support

For issues or questions:
- Check the console for errors
- Verify all dependencies are installed
- Ensure models are in correct locations

---

**Enjoy using MegaAI! 🚀**
