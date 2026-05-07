# api_server.py
# Flask API Server to connect HTML/CSS/JS frontend with Python backend modules

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
import pickle
import joblib
import numpy as np
import pandas as pd
from pathlib import Path
import re
from io import BytesIO
from werkzeug.utils import secure_filename
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import json
from datetime import datetime, timedelta

# Add paths for modules
BASE_DIR = Path(__file__).parent
sys.path.append(str(BASE_DIR))

# Optional imports
try:
    from PyPDF2 import PdfReader
except:
    PdfReader = None

try:
    import docx2txt
except:
    docx2txt = None

try:
    import yfinance as yf
except:
    yf = None

# Initialize Flask app
app = Flask(__name__, static_folder='.')
CORS(app)  # Enable CORS for all routes

# Configuration
UPLOAD_FOLDER = BASE_DIR / 'uploads'
UPLOAD_FOLDER.mkdir(exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Email Configuration (You need to configure these with your email provider)
# To use Gmail:
# 1. Enable 2-factor authentication on your Google account
# 2. Generate an App Password: https://myaccount.google.com/apppasswords
# 3. Replace 'your_app_password_here' with the generated app password
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'pujanshah1905@gmail.com',
    'sender_password': 'rqoh kyvo wgto thsk',
    'use_tls': True
}

# In-memory storage for OTPs (In production, use a database)
OTPs = {}

# User data storage
USERS_FILE = BASE_DIR / 'users.json'

# Load existing users from file, or create empty dict if file doesn't exist
try:
    with open(USERS_FILE, 'r') as f:
        USERS = json.load(f)
except FileNotFoundError:
    USERS = {}


# ============================================
# LOAD ML MODELS
# ============================================

health_base = BASE_DIR / "AI Health assitant"
spam_dir = BASE_DIR / "AI-Spam Detection"

# Health models
health_models = {}
try:
    health_models["diabetes"] = pickle.load(open(health_base/"saved_models"/"diabetes_model.sav", "rb"))
    health_models["heart"] = pickle.load(open(health_base/"saved_models"/"heart_disease_model.sav", "rb"))
    health_models["parkinsons"] = pickle.load(open(health_base/"saved_models"/"parkinsons_model.sav", "rb"))
    print("✓ Health models loaded successfully")
except Exception as e:
    print(f"✗ Error loading health models: {e}")

# Spam detection model
spam_model = None
spam_vectorizer = None
try:
    spam_model = joblib.load(spam_dir / "spam_classifier_model.pkl")
    spam_vectorizer = joblib.load(spam_dir / "vectorizer.pkl")
    print("✓ Spam detection model loaded successfully")
except Exception as e:
    print(f"✗ Error loading spam model: {e}")

# ============================================
# HELPER FUNCTIONS
# ============================================

def extract_text_from_pdf(file_bytes):
    """Extract text from PDF file."""
    if PdfReader is None:
        return ""
    try:
        reader = PdfReader(file_bytes)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def extract_resume_text(file):
    """Extract text from resume file (PDF, DOCX, TXT)."""
    filename = file.filename.lower()
    
    if filename.endswith('.txt'):
        return file.read().decode('utf-8', errors='ignore')
    
    elif filename.endswith('.pdf'):
        if PdfReader is None:
            return ""
        try:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""
    
    elif filename.endswith('.docx'):
        if docx2txt is None:
            return ""
        try:
            # Save temporarily
            temp_path = UPLOAD_FOLDER / secure_filename(file.filename)
            file.save(temp_path)
            text = docx2txt.process(temp_path)
            os.remove(temp_path)
            return text
        except Exception as e:
            print(f"Error reading DOCX: {e}")
            return ""
    
    return ""

SKILL_KEYWORDS = [
    "python", "java", "c++", "c#", "javascript", "typescript", "html", "css",
    "react", "node", "django", "flask", "spring", "angular",
    "sql", "mysql", "postgresql", "mongodb",
    "data analysis", "machine learning", "deep learning", "computer vision",
    "nlp", "pandas", "numpy", "tensorflow", "pytorch", "scikit-learn",
    "power bi", "tableau", "excel",
    "aws", "azure", "docker", "kubernetes", "git", "linux",
    "communication", "teamwork", "leadership", "problem solving",
    "time management", "critical thinking", "adaptability"
]

# Job category keywords for classification
JOB_CATEGORY_KEYWORDS = {
    "Software Engineering": ["python", "java", "javascript", "react", "node", "django", "flask", "spring", "angular", "c++", "c#", "full stack", "backend", "frontend", "software", "engineer", "developer"],
    "Data Science": ["data analysis", "machine learning", "deep learning", "nlp", "pandas", "numpy", "tensorflow", "pytorch", "scikit-learn", "sql", "mysql", "postgresql", "mongodb", "data scientist", "data analyst"],
    "DevOps/Cloud": ["aws", "azure", "docker", "kubernetes", "linux", "devops", "cloud", "infrastructure", "ci/cd", "jenkins", "terraform"],
    "Web Development": ["html", "css", "javascript", "react", "angular", "vue", "node", "express", "web developer", "frontend", "backend"],
    "Database Administration": ["sql", "mysql", "postgresql", "mongodb", "database", "db", "oracle", "sql server"],
    "Cybersecurity": ["security", "cyber", "network", "firewall", "encryption", "penetration", "vulnerability"],
    "Project Management": ["project manager", "pm", "agile", "scrum", "product", "management", "leadership", "teamwork"],
    "Marketing": ["marketing", "digital marketing", "social media", "advertising", "brand", "campaign", "seo", "sem"],
    "Finance": ["finance", "financial", "accounting", "banking", "investment", "trading", "risk", "analysis"],
    "Human Resources": ["hr", "human resources", "recruitment", "talent", "employee", "benefits", "onboarding"]
}

def extract_skills(text):
    """Extract skills from text."""
    lower = text.lower()
    found = []
    for skill in SKILL_KEYWORDS:
        if skill in lower:
            found.append(skill)
    return sorted(set(found))


def predict_job_category(text, skills):
    """Predict job category based on skills and keywords in resume."""
    lower = text.lower()
    category_scores = {}
    
    # Calculate score for each category based on keyword matches
    for category, keywords in JOB_CATEGORY_KEYWORDS.items():
        score = 0
        for keyword in keywords:
            # Count occurrences of each keyword in the text
            score += lower.count(keyword.lower())
        
        # Also count how many of the extracted skills belong to this category
        for skill in skills:
            if skill.lower() in [k.lower() for k in keywords]:
                score += 2  # Give more weight to skills that match the category
        
        category_scores[category] = score
    
    # Return the category with the highest score, or 'General' if no strong match
    if max(category_scores.values()) > 0:
        return max(category_scores, key=category_scores.get)
    else:
        return 'General/Other'

def extract_basic_info(text):
    """Extract name, email, phone from resume."""
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    name = lines[0] if lines else "Unknown"
    
    email_match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    email = email_match.group(0) if email_match else "Not found"
    
    phone_match = re.search(r"(\+?\d[\d\s\-]{8,15})", text)
    phone = phone_match.group(0) if phone_match else "Not found"
    
    return name, email, phone

def send_otp_email(email, otp):
    """Send OTP to user's email."""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = EMAIL_CONFIG['sender_email']
        msg['To'] = email
        msg['Subject'] = 'MegaAI - Your OTP Code'
        
        body = f"""
        <html>
        <body>
            <h2>MegaAI Account Verification</h2>
            <p>Hello,</p>
            <p>Your OTP code for MegaAI registration is:</p>
            <h1 style='color: #6366f1; font-size: 36px;'>{otp}</h1>
            <p>This code will expire in 5 minutes.</p>
            <p>If you didn't request this code, please ignore this email.</p>
            <br>
            <p>Best regards,<br>The MegaAI Team</p>
        </body>
        </html>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        # Create SMTP session
        server = smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])
        server.starttls()
        server.login(EMAIL_CONFIG['sender_email'], EMAIL_CONFIG['sender_password'])
        
        # Send email
        text = msg.as_string()
        server.sendmail(EMAIL_CONFIG['sender_email'], email, text)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def generate_otp():
    """Generate a 6-digit OTP."""
    return str(random.randint(100000, 999999))

def store_otp(email, otp):
    """Store OTP with expiration time."""
    expiration = datetime.now() + timedelta(minutes=5)
    OTPs[email] = {
        'otp': otp,
        'expires_at': expiration
    }

def verify_otp(email, otp):
    """Verify OTP and check expiration."""
    if email not in OTPs:
        return False
    
    stored_data = OTPs[email]
    if datetime.now() > stored_data['expires_at']:
        del OTPs[email]  # Remove expired OTP
        return False
    
    if stored_data['otp'] == otp:
        del OTPs[email]  # Remove used OTP
        return True
    
    return False

# ============================================
# API ROUTES
# ============================================

@app.route('/')
def index():
    """Serve the main HTML page."""
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS, images)."""
    return send_from_directory('.', path)

# ============================================
# HEALTH PREDICTION APIS
# ============================================

@app.route('/api/health/diabetes', methods=['POST'])
def predict_diabetes():
    """Predict diabetes risk."""
    try:
        data = request.json
        features = [
            float(data.get('pregnancies', 0)),
            float(data.get('glucose', 120)),
            float(data.get('bloodPressure', 70)),
            float(data.get('skinThickness', 20)),
            float(data.get('insulin', 80)),
            float(data.get('bmi', 25)),
            float(data.get('diabetesPedigreeFunction', 0.5)),
            float(data.get('age', 30))
        ]
        
        prediction = health_models["diabetes"].predict([features])[0]
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'result': 'High Risk' if prediction == 1 else 'Low Risk',
            'message': 'High risk of diabetes detected. Please consult a doctor.' if prediction == 1 
                      else 'Low risk of diabetes. Maintain a healthy lifestyle.'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/health/heart', methods=['POST'])
def predict_heart():
    """Predict heart disease risk."""
    try:
        data = request.json
        features = [
            float(data.get('age', 50)),
            float(data.get('sex', 1)),
            float(data.get('cp', 1)),
            float(data.get('trestbps', 120)),
            float(data.get('chol', 200)),
            float(data.get('fbs', 0)),
            float(data.get('restecg', 1)),
            float(data.get('thalach', 150)),
            float(data.get('exang', 0)),
            float(data.get('oldpeak', 1.0)),
            float(data.get('slope', 1)),
            float(data.get('ca', 0)),
            float(data.get('thal', 0))
        ]
        
        prediction = health_models["heart"].predict([features])[0]
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'result': 'High Risk' if prediction == 1 else 'Low Risk',
            'message': 'High risk of heart disease detected. Please consult a cardiologist.' if prediction == 1 
                      else 'Low risk of heart disease. Keep up the healthy lifestyle!'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/health/parkinsons', methods=['POST'])
def predict_parkinsons():
    """Predict Parkinson's disease risk."""
    try:
        data = request.json
        features = [
            float(data.get('fo', 150)),
            float(data.get('fhi', 200)),
            float(data.get('flo', 100)),
            float(data.get('jitterPercent', 0.5)),
            float(data.get('jitterAbs', 0.0001)),
            float(data.get('rap', 0.01)),
            float(data.get('ppq', 0.01)),
            float(data.get('ddp', 0.03)),
            float(data.get('shimmer', 0.03)),
            float(data.get('shimmerDb', 0.3)),
            float(data.get('apq3', 0.02)),
            float(data.get('apq5', 0.02)),
            float(data.get('apq', 0.03)),
            float(data.get('dda', 0.05)),
            float(data.get('nhr', 0.02)),
            float(data.get('hnr', 20)),
            float(data.get('rpde', 0.5)),
            float(data.get('dfa', 0.7)),
            float(data.get('spread1', -5)),
            float(data.get('spread2', 0.2)),
            float(data.get('d2', 2)),
            float(data.get('ppe', 0.2))
        ]
        
        prediction = health_models["parkinsons"].predict([features])[0]
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'result': 'High Risk' if prediction == 1 else 'Low Risk',
            'message': "High probability of Parkinson's. Please consult a neurologist." if prediction == 1 
                      else "Low probability of Parkinson's disease."
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/health/bmi', methods=['POST'])
def calculate_bmi():
    """Calculate BMI."""
    try:
        data = request.json
        height_cm = float(data.get('height', 170))
        weight_kg = float(data.get('weight', 65))
        
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        
        min_weight = 18.5 * (height_m ** 2)
        max_weight = 24.9 * (height_m ** 2)
        
        return jsonify({
            'success': True,
            'bmi': round(bmi, 1),
            'category': category,
            'idealRange': f"{min_weight:.1f} - {max_weight:.1f} kg"
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# SPAM DETECTION API
# ============================================

@app.route('/api/spam/detect', methods=['POST'])
def detect_spam():
    """Detect if message is spam."""
    try:
        data = request.json
        message = data.get('message', '')
        
        if not message.strip():
            return jsonify({'success': False, 'error': 'Empty message'}), 400
        
        X = spam_vectorizer.transform([message])
        prediction = spam_model.predict(X)[0]
        
        probability = 0.0
        if hasattr(spam_model, 'predict_proba'):
            probability = spam_model.predict_proba(X).max()
        
        return jsonify({
            'success': True,
            'prediction': int(prediction),
            'result': 'Spam' if prediction == 1 else 'Ham (Not Spam)',
            'confidence': float(probability * 100)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# RESUME SCREENING API
# ============================================

@app.route('/api/resume/analyze', methods=['POST'])
def analyze_resume():
    """Analyze uploaded resume."""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        # Extract text
        text = extract_resume_text(file)
        if not text:
            return jsonify({'success': False, 'error': 'Could not extract text from resume'}), 400
        
        # Extract information
        name, email, phone = extract_basic_info(text)
        skills = extract_skills(text)
        
        # Predict job category
        job_category = predict_job_category(text, skills)
        
        # Calculate ATS score
        lower = text.lower()
        has_email = (email != "Not found")
        has_phone = (phone != "Not found")
        
        skill_score = min(len(skills) * 4, 40)
        
        contact_score = 0
        if has_email:
            contact_score += 5
        if has_phone:
            contact_score += 5
        
        structure_sections = ["experience", "projects", "skills", "education"]
        structure_hits = sum(1 for s in structure_sections if s in lower)
        structure_score = min(structure_hits * 5, 20)
        
        lines = [l for l in text.splitlines() if l.strip()]
        num_lines = len(lines)
        
        if num_lines < 15:
            length_score = 5
        elif num_lines > 80:
            length_score = 5
        else:
            length_score = 20
        
        ats_score = skill_score + contact_score + structure_score + length_score
        ats_score = max(0, min(100, ats_score))
        
        return jsonify({
            'success': True,
            'name': name,
            'email': email,
            'phone': phone,
            'skills': skills,
            'skillCount': len(skills),
            'jobCategory': job_category,
            'atsScore': int(ats_score),
            'textPreview': text[:500]
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# FINANCE CALCULATOR APIS
# ============================================

@app.route('/api/finance/budget', methods=['POST'])
def calculate_budget():
    """Calculate budget analysis."""
    try:
        data = request.json
        income = float(data.get('income', 0))
        expenses = {
            'housing': float(data.get('housing', 0)),
            'food': float(data.get('food', 0)),
            'transport': float(data.get('transport', 0)),
            'utilities': float(data.get('utilities', 0)),
            'entertainment': float(data.get('entertainment', 0)),
            'other': float(data.get('other', 0))
        }
        
        total_expenses = sum(expenses.values())
        remaining = income - total_expenses
        savings_rate = (remaining / income * 100) if income > 0 else 0
        
        if savings_rate >= 20:
            advice = "Excellent! You're saving over 20% of your income."
        elif savings_rate >= 10:
            advice = "Good! Try to push savings above 20%."
        elif savings_rate >= 0:
            advice = "Low savings. Try cutting non-essential expenses."
        else:
            advice = "You're spending more than you earn. Serious corrections needed."
        
        return jsonify({
            'success': True,
            'totalExpenses': round(total_expenses, 2),
            'remaining': round(remaining, 2),
            'savingsRate': round(savings_rate, 1),
            'advice': advice
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/finance/investment', methods=['POST'])
def calculate_investment():
    """Calculate investment growth."""
    try:
        data = request.json
        principal = float(data.get('principal', 0))
        monthly = float(data.get('monthly', 0))
        rate = float(data.get('rate', 10)) / 100
        years = float(data.get('years', 10))
        
        monthly_rate = rate / 12
        months = int(years * 12)
        
        if monthly_rate == 0:
            fv_principal = principal
            fv_monthly = monthly * months
        else:
            fv_principal = principal * ((1 + monthly_rate) ** months)
            fv_monthly = monthly * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        
        total_value = fv_principal + fv_monthly
        total_invested = principal + monthly * months
        gain = total_value - total_invested
        
        return jsonify({
            'success': True,
            'totalInvested': round(total_invested, 2),
            'estimatedGains': round(gain, 2),
            'futureValue': round(total_value, 2)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/finance/loan', methods=['POST'])
def calculate_loan():
    """Calculate loan EMI."""
    try:
        data = request.json
        amount = float(data.get('amount', 0))
        annual_rate = float(data.get('rate', 9)) / 100
        term_years = float(data.get('years', 5))
        
        i = annual_rate / 12
        n = term_years * 12
        
        if i == 0:
            emi = amount / n
        else:
            emi = (amount * i * (1 + i) ** n) / ((1 + i) ** n - 1)
        
        total_payment = emi * n
        total_interest = total_payment - amount
        
        return jsonify({
            'success': True,
            'monthlyEMI': round(emi, 2),
            'totalInterest': round(total_interest, 2),
            'totalPayment': round(total_payment, 2)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# STOCK PRICE API
# ============================================

@app.route('/api/stock/info', methods=['GET'])
def get_stock_info():
    """Get stock information."""
    try:
        if yf is None:
            return jsonify({'success': False, 'error': 'yfinance not installed'}), 400
        
        ticker = request.args.get('ticker', 'AAPL')
        stock = yf.Ticker(ticker)
        info = stock.info
        
        return jsonify({
            'success': True,
            'symbol': ticker,
            'name': info.get('longName', ticker),
            'price': info.get('currentPrice', 0),
            'change': info.get('regularMarketChange', 0),
            'changePercent': info.get('regularMarketChangePercent', 0)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

# ============================================
# AUTHENTICATION APIs
# ============================================

@app.route('/api/auth/register', methods=['POST'])
def register_user():
    """Register a new user and store to file."""
    try:
        data = request.json
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not username or not email or not password:
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400
        
        # Check if user already exists
        if username in USERS:
            return jsonify({'success': False, 'error': 'Username already exists'}), 400
        
        # In a real application, you would hash the password
        # For demo purposes, we'll store the password as-is (not secure)
        USERS[username] = {
            'email': email,
            'password': password,  # Should be hashed in production
            'created_at': datetime.now().isoformat()
        }
        
        # Save users to file
        with open(USERS_FILE, 'w') as f:
            json.dump(USERS, f, indent=2)
        
        return jsonify({
            'success': True,
            'message': 'Registration successful. Welcome to MegaAI!'
        })
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Removed OTP verification route

# Removed resend OTP route

@app.route('/api/auth/login', methods=['POST'])
def login_user():
    """Login user by verifying against stored data."""
    try:
        data = request.json
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'success': False, 'error': 'Missing username or password'}), 400
        
        # Check if user exists and password matches
        if username in USERS and USERS[username]['password'] == password:
            user_data = USERS[username]
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'user': {
                    'username': username,
                    'email': user_data['email']
                }
            })
        else:
            return jsonify({'success': False, 'error': 'Invalid username or password'}), 400
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============================================
# CONTACT FORM API - REMOVED (Using EmailJS instead)
# ============================================

# The contact form now uses EmailJS directly from the frontend
# See enhanced_index.html for the EmailJS implementation

# ============================================
# HEALTH CHECK
# ============================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """API health check."""
    return jsonify({
        'status': 'healthy',
        'models_loaded': {
            'diabetes': 'diabetes' in health_models,
            'heart': 'heart' in health_models,
            'parkinsons': 'parkinsons' in health_models,
            'spam': spam_model is not None
        }
    })

# ============================================
# RUN SERVER
# ============================================

if __name__ == '__main__':
    print("=" * 60)
    print("🤖 MegaAI API Server Starting...")
    print("=" * 60)
    print(f"📁 Base Directory: {BASE_DIR}")
    print(f"📊 Models Status:")
    print(f"   - Health Models: {'✓' if health_models else '✗'}")
    print(f"   - Spam Model: {'✓' if spam_model else '✗'}")
    print("=" * 60)
    print("🌐 Server running at: http://localhost:5000")
    print("📖 API Documentation: http://localhost:5000/api/health")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
