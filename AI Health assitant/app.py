import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import json
from datetime import datetime, timedelta, time
import plotly.express as px
import plotly.graph_objects as go
from openai import OpenAI
from dotenv import load_dotenv
import numpy as np

# Imports for Brain Tumor Detection
try:
    import cv2
    from tensorflow.keras.models import load_model
    TENSORFLOW_INSTALLED = True
except ImportError:
    TENSORFLOW_INSTALLED = False

# Set page configuration
st.set_page_config(
    page_title="🏥 Health Assistant",
    layout="wide",
    page_icon="🧑‍⚕️",
    initial_sidebar_state="expanded"
)

# --- PATIENT-FOCUSED MODULES ---

# Function to add prediction to history (centralized)
def add_to_history(patient_name, prediction_type, inputs, result, risk_level):
    history_entry = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'patient_name': patient_name,
        'type': prediction_type,
        'inputs': inputs,
        'result': result,
        'risk_level': risk_level
    }
    st.session_state.prediction_history.append(history_entry)

def bmi_calculator():
    st.markdown("## ⚖️ BMI Calculator")
    with st.expander("ℹ️ About BMI"):
        st.markdown("""
        Body Mass Index (BMI) is a simple calculation using a person's height and weight.
        - Underweight: BMI < 18.5
        - Normal weight: 18.5 ≤ BMI < 25
        - Overweight: 25 ≤ BMI < 30
        - Obesity: BMI ≥ 30
        """)
    
    col1, col2 = st.columns(2)
    with col1:
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, key="bmi_height")
    with col2:
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=300.0, value=70.0, key="bmi_weight")
    
    if st.button("Calculate BMI", key="calculate_bmi", use_container_width=True):
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        
        if bmi < 18.5:
            category = "Underweight"
            color = "#3498db"
            risk = "High"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
            color = "#2ecc71"
            risk = "Low"
        elif 25 <= bmi < 30:
            category = "Overweight"
            color = "#f39c12"
            risk = "Medium"
        else:
            category = "Obesity"
            color = "#e74c3c"
            risk = "High"
        
        st.markdown(f"""
        <div style='background-color:#1a1a1a; padding:20px; border-radius:10px; border-left:4px solid {color}'>
            <h3>Your BMI: {bmi:.1f}</h3>
            <p>Category: <strong style='color:{color}'>{category}</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        inputs = {'height': height, 'weight': weight}
        add_to_history(st.session_state.username, 'BMI Calculation', inputs, category, risk)

def bmr_calculator():
    st.markdown("## 🔥 BMR Calculator")
    with st.expander("ℹ️ About BMR"):
        st.markdown("Basal Metabolic Rate (BMR) is the number of calories your body needs at rest.")
    
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=30, key="bmr_age")
        gender = st.radio("Gender", ["Male", "Female"], key="bmr_gender")
    with col2:
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, value=170.0, key="bmr_height")
        weight = st.number_input("Weight (kg)", min_value=30.0, max_value=300.0, value=70.0, key="bmr_weight")
    
    if st.button("Calculate BMR", key="calculate_bmr", use_container_width=True):
        if gender == "Male":
            bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)
        else:
            bmr = 447.593 + (9.247 * weight) + (3.098 * height) - (4.330 * age)
        
        st.markdown(f"""
        <div style='background-color:#1a1a1a; padding:20px; border-radius:10px; border-left:4px solid #9b59b6'>
            <h3>Your BMR: {bmr:.0f} calories/day</h3>
            <p>This is how many calories your body needs at complete rest.</p>
        </div>
        """, unsafe_allow_html=True)
        
        inputs = {'age': age, 'gender': gender, 'height': height, 'weight': weight}
        add_to_history(st.session_state.username, 'BMR Calculation', inputs, f"{bmr:.0f} calories", 'N/A')

def symptoms_checker():
    st.markdown("## 🤒 Symptoms Checker")
    st.info("This AI-powered tool helps you understand possible conditions based on your symptoms. **This is not a substitute for professional medical advice.**")
    
    common_symptoms = ["Fever", "Headache", "Cough", "Fatigue", "Sore throat", "Shortness of breath", "Muscle aches", "Nausea", "Diarrhea", "Chest pain", "Dizziness", "Loss of taste/smell"]
    
    selected_symptoms = st.multiselect("Select your symptoms:", common_symptoms, key="symptoms_select")
    duration = st.selectbox("How long have you had these symptoms?", ["Less than 24 hours", "1-3 days", "4-7 days", "1-2 weeks", "More than 2 weeks"], key="symptoms_duration")
    
    if st.button("Analyze Symptoms", key="analyze_symptoms", use_container_width=True):
        if not selected_symptoms:
            st.warning("Please select at least one symptom.")
        else:
            num_symptoms = len(selected_symptoms)
            risk = "Low"
            
            if "Chest pain" in selected_symptoms or "Shortness of breath" in selected_symptoms:
                possible_conditions = ["Heart-related issue", "Acid reflux", "Muscle strain", "Anxiety"]
                advice = "Seek immediate medical attention if chest pain or shortness of breath is severe or persistent."
                risk = "High"
            elif "Fever" in selected_symptoms and "Cough" in selected_symptoms:
                possible_conditions = ["Common cold", "Flu", "COVID-19", "Pneumonia"]
                advice = "Consider getting tested for flu or COVID-19 if symptoms persist. Rest and stay hydrated."
                risk = "Medium"
            else:
                possible_conditions = ["Viral infection", "Bacterial infection", "Allergies"]
                advice = "Monitor symptoms and consult a doctor if they worsen or do not improve."
                risk = "Low"
            
            st.markdown(f"""
            <div style='background-color:#1a1a1a; padding:20px; border-radius:10px; border-left:4px solid #f39c12'>
                <h3>Possible Conditions (for informational purposes):</h3>
                <ul>{"".join([f"<li>{cond}</li>" for cond in possible_conditions])}</ul>
                <p><strong>General Advice:</strong> {advice}</p>
            </div>
            """, unsafe_allow_html=True)
            
            inputs = {'symptoms': selected_symptoms, 'duration': duration}
            add_to_history(st.session_state.username, 'Symptoms Check', inputs, f"{num_symptoms} symptoms: {', '.join(selected_symptoms)}", risk)

def mental_health():
    st.markdown("## 🧠 Mental Health Assessment (PHQ-9)")
    st.info("This is a standard screening tool, not a diagnosis. Your answers are private. If you're in distress, please contact a mental health professional.")
    
    questions = [
        "Little interest or pleasure in doing things", "Feeling down, depressed, or hopeless", "Trouble falling or staying asleep, or sleeping too much",
        "Feeling tired or having little energy", "Poor appetite or overeating", "Feeling bad about yourself - or that you're a failure or have let yourself or your family down",
        "Trouble concentrating on things, such as reading the newspaper or watching television",
        "Moving or speaking so slowly that other people could have noticed. Or the opposite - being so fidgety or restless that you have been moving around a lot more than usual",
        "Thoughts that you would be better off dead or of hurting yourself in some way"
    ]
    
    st.markdown("### Over the last 2 weeks, how often have you been bothered by the following problems?")
    
    scores = []
    options = ["Not at all", "Several days", "More than half the days", "Nearly every day"]
    score_map = {option: i for i, option in enumerate(options)}
    
    for i, question in enumerate(questions):
        response = st.radio(question, options, key=f"mental_health_q{i}", horizontal=True)
        scores.append({"question": question, "response": response, "score": score_map[response]})
    
    if st.button("Complete Assessment", key="complete_mental_health", use_container_width=True):
        total_score = sum(item['score'] for item in scores)
        
        if total_score <= 4:
            result, color, advice, risk = "Minimal depression", "#2ecc71", "Your mood is likely within the normal range.", "Low"
        elif 5 <= total_score <= 9:
            result, color, advice, risk = "Mild depression", "#f1c40f", "You may be experiencing mild depression. Consider monitoring your mood and talking to someone.", "Medium"
        elif 10 <= total_score <= 14:
            result, color, advice, risk = "Moderate depression", "#e67e22", "You may be experiencing moderate depression. Talking to a doctor or mental health professional is recommended.", "High"
        else:
            result, color, advice, risk = "Severe depression", "#e74c3c", "You may be experiencing severe depression. It is important to seek professional help as soon as possible.", "High"
        
        st.markdown(f"""
        <div style='background-color:#1a1a1a; padding:20px; border-radius:10px; border-left:4px solid {color}'>
            <h3>Assessment Score: {total_score}</h3>
            <p><strong>Result:</strong> <strong style='color:{color}'>{result}</strong></p>
            <p><strong>Advice:</strong> {advice}</p>
        </div>
        """, unsafe_allow_html=True)
        
        inputs = {'responses': [s['response'] for s in scores]}
        add_to_history(st.session_state.username, 'Mental Health Assessment', inputs, f"Score: {total_score} ({result})", risk)

def sleep_tracker():
    st.markdown("## 😴 Sleep Tracker")
    st.info("Track your sleep patterns to understand your sleep quality. Adults typically need 7-9 hours of sleep per night.")
    
    if 'sleep_data' not in st.session_state:
        st.session_state.sleep_data = []
    
    with st.form("sleep_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            sleep_date = st.date_input("Date of Waking Up", key="sleep_date")
        with col2:
            bedtime = st.time_input("Bedtime (Previous Night)", value=time(22, 0), key="sleep_bedtime")
        with col3:
            wakeup_time = st.time_input("Wake-up time", value=time(7, 0), key="sleep_wakeup")
        
        quality = st.slider("Sleep quality (1=Poor, 10=Excellent)", 1, 10, 7, key="sleep_quality")
        submitted = st.form_submit_button("Add Sleep Record", use_container_width=True)

    if submitted:
        bedtime_dt = datetime.combine(sleep_date - timedelta(days=1), bedtime)
        wakeup_dt = datetime.combine(sleep_date, wakeup_time)
        duration = (wakeup_dt - bedtime_dt).total_seconds() / 3600
        
        if duration < 0:
            st.error("Wake-up time cannot be before bedtime.")
        else:
            record = {'date': sleep_date.strftime('%Y-%m-%d'), 'duration': duration, 'quality': quality}
            st.session_state.sleep_data.append(record)
            st.success(f"Sleep record added! Duration: {duration:.1f} hours.")
            st.rerun()

    if st.session_state.sleep_data:
        st.markdown("### Your Sleep History (last 30 days)")
        df = pd.DataFrame(st.session_state.sleep_data)
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date', ascending=False).head(30)
        
        st.dataframe(df.style.format({'duration': '{:.1f} hours'}), use_container_width=True)
        
        avg_duration = df['duration'].mean()
        avg_quality = df['quality'].mean()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Avg Duration (last 30d)", f"{avg_duration:.1f} hours")
        with col2:
            st.metric("Avg Quality (last 30d)", f"{avg_quality:.1f}/10")

        fig = go.Figure()
        fig.add_trace(go.Bar(x=df['date'], y=df['duration'], name='Duration (hours)'))
        fig.add_trace(go.Scatter(x=df['date'], y=df['quality'], name='Quality (1-10)', yaxis='y2', mode='lines+markers'))
        fig.update_layout(
            title='Sleep Duration & Quality Over Time', yaxis=dict(title='Duration (hours)'),
            yaxis2=dict(title='Quality', overlaying='y', side='right', range=[1, 10]),
            plot_bgcolor='#000000', paper_bgcolor='#1a1a1a', font_color='#ffffff',
        )
        st.plotly_chart(fig, use_container_width=True)

def medication_reminder():
    st.markdown("## 💊 Medication Reminder")
    st.info("Set reminders for your medications. This is a simple tracker and does not send notifications.")
    
    if 'medication_data' not in st.session_state:
        st.session_state.medication_data = []
    
    with st.expander("Add New Medication"):
        with st.form("med_form", clear_on_submit=True):
            med_name = st.text_input("Medication Name")
            dosage = st.text_input("Dosage", placeholder="e.g., 1 tablet, 50mg")
            frequency = st.selectbox("Frequency", ["Once daily", "Twice daily", "Three times daily", "As needed", "Weekly"])
            submitted = st.form_submit_button("Add Medication")
            if submitted and med_name:
                med = {'name': med_name, 'dosage': dosage, 'frequency': frequency}
                st.session_state.medication_data.append(med)
                st.rerun()

    if st.session_state.medication_data:
        st.markdown("### Your Medications")
        for i, med in enumerate(st.session_state.medication_data):
            col1, col2, col3, col4 = st.columns([3,2,2,1])
            with col1:
                st.write(f"**{med['name']}**")
            with col2:
                st.write(med['dosage'])
            with col3:
                st.write(med['frequency'])
            with col4:
                if st.button("❌", key=f"remove_med_{i}", help="Remove this medication"):
                    st.session_state.medication_data.pop(i)
                    st.rerun()
            st.divider()

# --- CORE APP INFRASTRUCTURE ---

# Initialize session state for histories
if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []
if 'chatbot_history' not in st.session_state:
    st.session_state.chatbot_history = []

# Configure DeepSeek API
load_dotenv()
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

# Custom CSS
st.markdown("""
<style>
    /* Main theme colors - Black based */
    .stApp { background-color: #000000; color: #ffffff; }
    .main-header { font-size: 3rem; color: #ffffff; text-align: center; margin-bottom: 2rem; text-shadow: 2px 2px 4px rgba(255,255,255,0.1); background: linear-gradient(45deg, #1a1a1a, #2d2d2d); padding: 2rem; border-radius: 15px; border: 2px solid #333333; }
    .prediction-container { background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%); padding: 2rem; border-radius: 15px; margin: 1rem 0; color: white; box-shadow: 0 8px 32px rgba(255,255,255,0.1); border: 1px solid #333333; }
    .input-section { background: #1a1a1a; padding: 1.5rem; border-radius: 10px; margin: 1rem 0; border-left: 4px solid #ffffff; border: 1px solid #333333; }
    .result-positive { background: linear-gradient(135deg, #cc0000, #990000); color: white; padding: 1rem; border-radius: 10px; font-weight: bold; text-align: center; margin: 1rem 0; border: 2px solid #ff3333; }
    .result-negative { background: linear-gradient(135deg, #006600, #004d00); color: white; padding: 1rem; border-radius: 10px; font-weight: bold; text-align: center; margin: 1rem 0; border: 2px solid #00cc00; }
    .info-card { background: #1a1a1a; padding: 1rem; border-radius: 8px; border-left: 4px solid #ffffff; margin: 1rem 0; border: 1px solid #333333; color: #ffffff; }
    .history-card { background: #1a1a1a; padding: 1rem; border-radius: 10px; margin: 0.5rem 0; border: 1px solid #333333; color: #ffffff; }
    .metric-container { background: #1a1a1a; padding: 1rem; border-radius: 10px; text-align: center; border: 1px solid #333333; color: #ffffff; }
    .stButton > button { background-color: #1a1a1a; color: #ffffff; border: 2px solid #ffffff; border-radius: 10px; font-weight: bold; }
    .stButton > button:hover { background-color: #2d2d2d; border-color: #cccccc; }
    /* Sidebar styling */
    .css-1d391kg { background-color: #0d0d0d; }


/* Sidebar container glow effect */
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(135deg, #0d0d0d, #1a1a1a);
    box-shadow: 0 0 20px rgba(0, 255, 255, 0.1);
    border-radius: 15px;
    padding: 15px;
    transition: all 0.3s ease-in-out;
}

/* On hover, animate sidebar items */
[data-testid="stSidebar"] .nav-link:hover {
    background-color: #1f2833 !important;
    transform: scale(1.02);
    transition: 0.2s ease-in-out;
}

/* Center spinner in the middle of the screen */
.stSpinner {
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    height: 100vh !important;
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    z-index: 9999 !important;
    background-color: rgba(0, 0, 0, 0.7) !important;
}

.stSpinner > div {
    margin: 0 auto !important;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🏥 AI Health Assistant</h1>', unsafe_allow_html=True)

# Define paths
working_dir = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(working_dir, 'images')
os.makedirs(IMAGE_DIR, exist_ok=True)

# Load ML/DL Models
try:
    diabetes_model = pickle.load(open(f'{working_dir}/saved_models/diabetes_model.sav', 'rb'))
    heart_disease_model = pickle.load(open(f'{working_dir}/saved_models/heart_disease_model.sav', 'rb'))
    parkinsons_model = pickle.load(open(f'{working_dir}/saved_models/parkinsons_model.sav', 'rb'))
except FileNotFoundError:
    st.error("⚠️ Core model files not found. Please ensure the saved_models directory exists with the required .sav files.")
    st.stop()

# Global model cache with universal caching system
global_model_cache = {}

# Import universal caching system (if available)
try:
    from universal_model_cache import global_cache, cache_health_predictions
    USE_UNIVERSAL_CACHE = True
except ImportError:
    USE_UNIVERSAL_CACHE = False
    print("Universal cache not available, using local caching")

def load_tf_model(model_name):
    # Check universal cache first (if available)
    if USE_UNIVERSAL_CACHE:
        cache_key = f"tf_model_{model_name}"
        if cache_key in global_model_cache:
            print(f"Using cached model: {model_name}")
            return global_model_cache[cache_key]
    
    # Check local cache
    if model_name in global_model_cache:
        print(f"Using local cached model: {model_name}")
        return global_model_cache[model_name]
        
    if not TENSORFLOW_INSTALLED: 
        print(f"TensorFlow not installed for {model_name}")
        return None
    
    model_path = os.path.join(working_dir, 'saved_models', model_name)
    
    if not os.path.exists(model_path):
        print(f"Model file not found: {model_path}")
        return None
        
    try:
        print(f"Loading model: {model_name}")
        
        # Try loading with different options to handle compatibility
        try:
            # First try normal loading
            model = load_model(model_path, compile=False)
        except Exception as e1:
            print(f"Normal loading failed: {e1}")
            # If that fails, try with custom objects
            try:
                model = load_model(model_path, compile=False, custom_objects={})
            except Exception as e2:
                print(f"Custom objects loading failed: {e2}")
                raise e2
        
        # Ensure model is compiled for prediction
        if not hasattr(model, 'optimizer') or model.optimizer is None:
            model.compile(optimizer='adam', loss='categorical_crossentropy')
        
        # Cache the loaded model
        global_model_cache[model_name] = model
        if USE_UNIVERSAL_CACHE:
            global_model_cache[f"tf_model_{model_name}"] = model
            
        print(f"Model loaded and cached: {model_name}")
        return model
        
    except Exception as e:
        print(f"Error loading model {model_name}: {e}")
        return None

brain_tumor_model = load_tf_model('brain_tumor_model.h5')

# Debug information
if brain_tumor_model is not None:
    print(f"Model loaded successfully. Input shape: {brain_tumor_model.input_shape}")
    # Pre-warm the model with a dummy prediction
    try:
        import numpy as np
        dummy_input = np.random.rand(1, 64, 64, 3).astype(np.float32)
        _ = brain_tumor_model.predict(dummy_input, verbose=0)
        print("Model warmed up successfully")
    except Exception as warmup_error:
        print(f"Model warmup failed: {warmup_error}")
else:
    print("Failed to load brain tumor model")

# --- DATA EXPORT & ANALYSIS FUNCTIONS (for Doctor View) ---

def export_history_json():
    return json.dumps(st.session_state.prediction_history, indent=2)

def export_history_csv():
    if not st.session_state.prediction_history: return None
    df = pd.json_normalize(st.session_state.prediction_history, sep='_')
    return df.to_csv(index=False)

def create_trend_charts():
    if not st.session_state.prediction_history:
        st.info("No prediction history available for trend analysis.")
        return
    
    df_data = [{
        'timestamp': pd.to_datetime(entry['timestamp']), 'patient_name': entry['patient_name'],
        'type': entry['type'], 'risk_level': entry['risk_level'],
        'result': 1 if entry['risk_level'] == 'High' else (0.5 if entry['risk_level'] == 'Medium' else 0)
    } for entry in st.session_state.prediction_history]
    df = pd.DataFrame(df_data)
    
    patient_list = ['All'] + sorted(df['patient_name'].unique().tolist())
    selected_patient = st.selectbox("Analyze Trends for a Specific Patient", patient_list, key="trend_patient_select")
    if selected_patient != 'All': df = df[df['patient_name'] == selected_patient]
    
    if df.empty:
        st.warning(f"No data for patient: {selected_patient}")
        return

    col1, col2 = st.columns(2)
    with col1:
        risk_counts = df['risk_level'].value_counts()
        fig_pie = px.pie(values=risk_counts.values, names=risk_counts.index, title=f"Risk Level Distribution", color_discrete_map={'High': '#cc0000', 'Medium': '#f39c12', 'Low': '#006600'})
        fig_pie.update_layout(plot_bgcolor='#000000', paper_bgcolor='#1a1a1a', font_color='#ffffff')
        st.plotly_chart(fig_pie, use_container_width=True)
    with col2:
        type_counts = df['type'].value_counts()
        fig_bar = px.bar(x=type_counts.index, y=type_counts.values, title=f"Activities by Type", color=type_counts.values, color_continuous_scale='Viridis')
        fig_bar.update_layout(plot_bgcolor='#000000', paper_bgcolor='#1a1a1a', font_color='#ffffff')
        st.plotly_chart(fig_bar, use_container_width=True)
    
    if len(df) > 1:
        df_sorted = df.sort_values('timestamp')
        fig_timeline = px.scatter(df_sorted, x='timestamp', y='type', color='risk_level', size_max=15, title=f"Activity Timeline", color_discrete_map={'High': '#cc0000', 'Medium': '#f39c12', 'Low': '#006600'})
        fig_timeline.update_layout(plot_bgcolor='#000000', paper_bgcolor='#1a1a1a', font_color='#ffffff')
        st.plotly_chart(fig_timeline, use_container_width=True)

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("### 🛠️ Mode Selection")
    
    # Mode Switcher (replaces Login)
    mode = st.radio("Select View Mode", ["Patient", "Doctor"], key="mode_selector")
    st.session_state.user_type = mode.lower()
    
    # Simple username input for records
    user_name_input = st.text_input("Your Name (for records)", value="Guest User")
    st.session_state.username = user_name_input

    st.markdown("---")
    st.markdown("### 🩺 Navigation")
    
    menu_styles = {
        "container": {
            "padding": "10px",
            "background-color": "#0d0d0d",
            "border-radius": "15px",
            "box-shadow": "0 4px 10px rgba(255, 255, 255, 0.05)"
        },
        "icon": {
            "color": "#66fcf1",
            "font-size": "20px"
        },
        "nav-link": {
            "font-size": "16px",
            "color": "#c5c6c7",
            "padding": "12px 16px",
            "margin": "6px 0",
            "border-radius": "8px",
            "transition": "all 0.3s ease-in-out",
            "text-align": "left",
            "--hover-color": "#1f2833"
        },
        "nav-link-selected": {
            "background-color": "#45a29e",
            "color": "#ffffff",
            "font-weight": "bold",
            "box-shadow": "inset 0 0 10px rgba(255, 255, 255, 0.1)"
        }
    }

    if st.session_state.get('user_type') == 'doctor':
        selected = option_menu(
            'Doctor Tools',
            ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction', 'Brain Tumor Detection',
             'Prediction History', 'Trend Analysis', 'Export Data', 'Health Chatbot'],
            icons=['droplet-fill', 'heart-pulse-fill', 'brain', 'bi-person-badge-fill', 'bi-clipboard-data', 'graph-up', 'download', 'chat-dots-fill'],
            menu_icon='activity', default_index=0, styles=menu_styles
        )
    else: # Patient View
        selected = option_menu(
            'Patient Tools',
            ['Dashboard', 'BMI Calculator', 'BMR Calculator', 'Symptoms Checker', 
             'Mental Health', 'Sleep Tracker', 'Medication Reminder'],
            icons=['house-door-fill', 'person-arms-up', 'fire', 'bi-bandaid-fill', 'emoji-smile-fill', 'moon-stars-fill', 'bi-capsule-pill'],
            menu_icon='person-circle', default_index=0, styles=menu_styles
        )

    st.markdown("---")
    st.info("AI Health Assistant for informational purposes only. Always consult a professional.")
    
# --- MAIN PAGE DISPLAY LOGIC ---

# Patient View
if st.session_state.get('user_type') == 'patient':
    if selected == 'Dashboard':
        st.markdown("## 👤 Patient Dashboard")
        patient_history = [entry for entry in st.session_state.prediction_history if entry['patient_name'] == st.session_state.username]
        
        if patient_history:
            st.markdown("### Your Recent Activity")
            for entry in reversed(patient_history[-5:]):
                risk_map = {"High": "#cc0000", "Medium": "#f39c12", "Low": "#2ecc71", "N/A": "#888888"}
                risk_color = risk_map.get(entry['risk_level'], "#888888")
                st.markdown(f"""
                <div style='background-color:#1a1a1a; padding:15px; border-radius:10px; border-left:4px solid {risk_color}; margin-bottom:10px'>
                    <strong>{entry['type']}</strong> ({entry['timestamp']})<br>
                    Result: {entry['result']} | Risk: <strong style='color:{risk_color}'>{entry['risk_level']}</strong>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recent activity. Use the tools in the sidebar to get started!")
    else:
        # Dynamically call the selected patient function
        page_function = globals().get(selected.lower().replace(" ", "_"))
        if page_function:
            page_function()

# Doctor View
elif st.session_state.get('user_type') == 'doctor':
    # Diabetes Prediction Page
    if selected == 'Diabetes Prediction':
        st.markdown("## 🩸 Diabetes Prediction using Machine Learning")
        with st.expander("📋 About Diabetes Prediction"):
            st.markdown("This prediction model analyzes various health parameters to assess diabetes risk.")

        with st.container(border=True):
            st.markdown("### 📝 Enter Patient and Health Parameters")
            patient_name = st.text_input("👤 **Patient Name**", placeholder="e.g., Jane Doe", key="diabetes_patient_name")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                Pregnancies = st.number_input('🤰 Pregnancies', min_value=0, max_value=20, value=0, key="dp_pregnancies")
                SkinThickness = st.number_input('📏 Skin Thickness (mm)', min_value=0.0, max_value=100.0, value=20.0, key="dp_skinthickness")
            with col2:
                Glucose = st.number_input('🍭 Glucose (mg/dL)', min_value=0.0, max_value=300.0, value=120.0, key="dp_glucose")
                Insulin = st.number_input('💉 Insulin (μU/mL)', min_value=0.0, max_value=900.0, value=80.0, key="dp_insulin")
            with col3:
                BloodPressure = st.number_input('💓 Blood Pressure (mmHg)', min_value=0.0, max_value=200.0, value=80.0, key="dp_bloodpressure")
                BMI = st.number_input('⚖️ BMI (kg/m²)', min_value=0.0, max_value=70.0, value=25.0, key="dp_bmi")
            
            col1, col2 = st.columns(2)
            with col1:
                DiabetesPedigreeFunction = st.number_input('🧬 Diabetes Pedigree Function', min_value=0.0, max_value=3.0, value=0.5, step=0.01, key="dp_dpf")
            with col2:
                Age = st.number_input('🎂 Age (years)', min_value=1, max_value=120, value=30, key="dp_age")

            if st.button('🔬 Run Diabetes Test', type="primary", use_container_width=True, key="run_diabetes_test"):
                if not patient_name:
                    st.warning("⚠️ Please enter a patient name.")
                else:
                    user_input = [float(Pregnancies), float(Glucose), float(BloodPressure), float(SkinThickness), float(Insulin), float(BMI), float(DiabetesPedigreeFunction), float(Age)]
                    diab_prediction = diabetes_model.predict([user_input])
                    inputs = {'Pregnancies': Pregnancies, 'Glucose': Glucose, 'BloodPressure': BloodPressure, 'SkinThickness': SkinThickness, 'Insulin': Insulin, 'BMI': BMI, 'DiabetesPedigreeFunction': DiabetesPedigreeFunction, 'Age': Age}

                    if diab_prediction[0] == 1:
                        st.markdown('<div class="result-positive">⚠️ High Risk: The model suggests increased diabetes risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Diabetes Prediction', inputs, 'Positive', 'High')
                    else:
                        st.markdown('<div class="result-negative">✅ Low Risk: The model suggests lower diabetes risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Diabetes Prediction', inputs, 'Negative', 'Low')

    # Heart Disease Prediction Page
    elif selected == 'Heart Disease Prediction':
        st.markdown("## ❤️ Heart Disease Prediction using Machine Learning")
        with st.expander("📋 About Heart Disease Prediction"):
            st.markdown("This model analyzes cardiovascular parameters to assess heart disease risk.")

        with st.container(border=True):
            st.markdown("### 📝 Enter Patient and Cardiovascular Parameters")
            patient_name = st.text_input("👤 **Patient Name**", placeholder="e.g., John Smith", key="heart_patient_name")

            col1, col2, col3 = st.columns(3)
            with col1:
                age = st.number_input('🎂 Age (years)', min_value=1, max_value=120, value=50, key="hd_age")
                trestbps = st.number_input('💓 Resting BP (mmHg)', min_value=50.0, max_value=250.0, value=120.0, key="hd_trestbps")
                restecg = st.selectbox('📊 Resting ECG', [0, 1, 2], format_func=lambda x: {0: "Normal", 1: "ST-T Abnormality", 2: "LV Hypertrophy"}[x], key="hd_restecg")
                oldpeak = st.number_input('📈 ST Depression', min_value=0.0, max_value=10.0, value=1.0, step=0.1, key="hd_oldpeak")
            with col2:
                sex = st.selectbox('👤 Sex', [0, 1], format_func=lambda x: "Female" if x == 0 else "Male", key="hd_sex")
                chol = st.number_input('🧪 Cholesterol (mg/dl)', min_value=100.0, max_value=600.0, value=200.0, key="hd_chol")
                thalach = st.number_input('💨 Max Heart Rate', min_value=50.0, max_value=250.0, value=150.0, key="hd_thalach")
                slope = st.selectbox('📊 ST Slope', [0, 1, 2], format_func=lambda x: {0: "Upsloping", 1: "Flat", 2: "Downsloping"}[x], key="hd_slope")
            with col3:
                cp = st.selectbox('🫀 Chest Pain Type', [0, 1, 2, 3], format_func=lambda x: {0: "Typical", 1: "Atypical", 2: "Non-anginal", 3: "Asymptomatic"}[x], key="hd_cp")
                fbs = st.selectbox('🍭 Fasting BS > 120', [0, 1], format_func=lambda x: "No" if x == 0 else "Yes", key="hd_fbs")
                exang = st.selectbox('🏃 Exercise Angina', [0, 1], format_func=lambda x: "No" if x == 0 else "Yes", key="hd_exang")
                ca = st.selectbox('🔬 Major Vessels (0-3)', [0, 1, 2, 3], key="hd_ca")
            thal = st.selectbox('🫀 Thalassemia', [0, 1, 2], format_func=lambda x: {0: "Normal", 1: "Fixed Defect", 2: "Reversible Defect"}[x], key="hd_thal")

            if st.button('🔬 Run Heart Disease Test', type="primary", use_container_width=True, key="run_heart_disease_test"):
                if not patient_name:
                    st.warning("⚠️ Please enter a patient name.")
                else:
                    user_input = [float(age), float(sex), float(cp), float(trestbps), float(chol), float(fbs), float(restecg), float(thalach), float(exang), float(oldpeak), float(slope), float(ca), float(thal)]
                    heart_prediction = heart_disease_model.predict([user_input])
                    inputs = {'age': age, 'sex': sex, 'cp': cp, 'trestbps': trestbps, 'chol': chol, 'fbs': fbs, 'restecg': restecg, 'thalach': thalach, 'exang': exang, 'oldpeak': oldpeak, 'slope': slope, 'ca': ca, 'thal': thal}

                    if heart_prediction[0] == 1:
                        st.markdown('<div class="result-positive">⚠️ High Risk: The model suggests increased heart disease risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Heart Disease Prediction', inputs, 'Positive', 'High')
                    else:
                        st.markdown('<div class="result-negative">✅ Low Risk: The model suggests lower heart disease risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Heart Disease Prediction', inputs, 'Negative', 'Low')

    # Parkinson's Prediction Page
    elif selected == "Parkinsons Prediction":
        st.markdown("## 🧠 Parkinson's Disease Prediction")
        with st.expander("📋 About Parkinson's Disease Prediction"):
            st.markdown("This model analyzes voice measurements to assess Parkinson's disease risk.")

        with st.container(border=True):
            st.markdown("### 📝 Enter Patient and Voice Analysis Parameters")
            patient_name = st.text_input("👤 **Patient Name**", placeholder="e.g., Robert Paulson", key="parkinsons_patient_name")
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                fo = st.number_input('MDVP:Fo(Hz)', value=150.0, key="pk_fo")
                RAP = st.number_input('MDVP:RAP', value=0.01, format="%.4f", key="pk_rap")
                Shimmer = st.number_input('MDVP:Shimmer', value=0.03, format="%.4f", key="pk_shimmer")
                NHR = st.number_input('NHR', value=0.02, format="%.4f", key="pk_nhr")
                D2 = st.number_input('D2', value=2.0, key="pk_d2")
            with col2:
                fhi = st.number_input('MDVP:Fhi(Hz)', value=200.0, key="pk_fhi")
                PPQ = st.number_input('MDVP:PPQ', value=0.01, format="%.4f", key="pk_ppq")
                APQ3 = st.number_input('Shimmer:APQ3', value=0.02, format="%.4f", key="pk_apq3")
                HNR = st.number_input('HNR', value=20.0, key="pk_hnr")
                spread1 = st.number_input('spread1', value=-5.0, key="pk_spread1")
            with col3:
                flo = st.number_input('MDVP:Flo(Hz)', value=100.0, key="pk_flo")
                DDP = st.number_input('Jitter:DDP', value=0.03, format="%.4f", key="pk_ddp")
                APQ5 = st.number_input('Shimmer:APQ5', value=0.02, format="%.4f", key="pk_apq5")
                RPDE = st.number_input('RPDE', value=0.5, key="pk_rpde")
                spread2 = st.number_input('spread2', value=0.2, key="pk_spread2")
            with col4:
                Jitter_percent = st.number_input('MDVP:Jitter(%)', value=0.5, key="pk_jitter_percent")
                Jitter_Abs = st.number_input('MDVP:Jitter(Abs)', value=0.0001, format="%.6f", key="pk_jitter_abs")
                APQ = st.number_input('MDVP:APQ', value=0.02, format="%.4f", key="pk_apq")
                DFA = st.number_input('DFA', value=0.7, key="pk_dfa")
                PPE = st.number_input('PPE', value=0.2, key="pk_ppe")

            if st.button("🔬 Run Parkinson's Test", type="primary", use_container_width=True, key="run_parkinsons_test"):
                if not patient_name:
                    st.warning("⚠️ Please enter a patient name.")
                else:
                    user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, 0.0, APQ3, APQ5, APQ, 0.0, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
                    # The original model used more features, so we need to ensure the list is complete. Filling missing ones with 0 or average values if known. Assuming a 22-feature model.
                    # Based on original app.py: Shimmer_dB, DDA were present. Let's add them.
                    full_input = [float(fo), float(fhi), float(flo), float(Jitter_percent), float(Jitter_Abs), float(RAP), float(PPQ), float(DDP), float(Shimmer), 0.3, float(APQ3), float(APQ5), float(APQ), 0.05, float(NHR), float(HNR), float(RPDE), float(DFA), float(spread1), float(spread2), float(D2), float(PPE)]
                    parkinsons_prediction = parkinsons_model.predict([full_input])
                    inputs = {k.split('_')[1]:v for k,v in locals().items() if k.startswith('pk_')}
                    
                    if parkinsons_prediction[0] == 1:
                        st.markdown('<div class="result-positive">⚠️ High Risk: The model suggests increased Parkinson\'s disease risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Parkinsons Prediction', inputs, 'Positive', 'High')
                    else:
                        st.markdown('<div class="result-negative">✅ Low Risk: The model suggests lower Parkinson\'s disease risk</div>', unsafe_allow_html=True)
                        add_to_history(patient_name, 'Parkinsons Prediction', inputs, 'Negative', 'Low')
    
    # Brain Tumor Detection Page
    elif selected == 'Brain Tumor Detection':
        st.markdown("## 🧠 Brain Tumor Detection using CNN")
        st.info("This model analyzes MRI scans to detect the presence of a brain tumor. Upload a clear MRI image.")

        if not TENSORFLOW_INSTALLED:
            st.error("⚠️ Feature unavailable. Missing dependencies. Please run: `pip install tensorflow opencv-python`")
            st.stop()
            
        if brain_tumor_model is None:
            st.error("⚠️ Model file 'brain_tumor_model.h5' not found in 'saved_models' directory.")
            st.stop()
            
        with st.container(border=True):
            patient_name = st.text_input("👤 **Patient Name**", placeholder="e.g., Alex Ray", key="braintumor_patient_name")
            uploaded_file = st.file_uploader("Choose an MRI image...", type=["jpg", "jpeg", "png"], key="braintumor_uploader")
            
            if uploaded_file is not None and patient_name:
                col1, col2 = st.columns(2)
                with col1:
                    st.image(uploaded_file, caption='Uploaded MRI Image', use_column_width=True)
                with col2:
                    with st.spinner("🔬 Analyzing image..."):
                        # Optimized image processing pipeline
                        try:
                            # Use PIL for more reliable image processing
                            from PIL import Image
                            import io
                            
                            # Reset file pointer
                            uploaded_file.seek(0)
                            image = Image.open(io.BytesIO(uploaded_file.read()))
                            
                            # Convert to RGB if needed
                            if image.mode != 'RGB':
                                image = image.convert('RGB')
                                
                            # Resize with optimized interpolation
                            image_resized = image.resize((64, 64), Image.LANCZOS)
                            img_array = np.array(image_resized, dtype=np.float32) / 255.0
                            img_input = np.expand_dims(img_array, axis=0)
                            
                        except Exception as img_error:
                            # Fallback to OpenCV
                            st.warning("PIL processing failed, using OpenCV fallback")
                            uploaded_file.seek(0)
                            file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
                            img = cv2.imdecode(file_bytes, 1)
                            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                            img_resized = cv2.resize(img_rgb, (64, 64), interpolation=cv2.INTER_LANCZOS4)
                            img_input = np.expand_dims(img_resized.astype(np.float32) / 255.0, axis=0)
                        
                        # Debug information
                        st.write(f"Input shape: {img_input.shape}")
                        st.write(f"Model input shape: {brain_tumor_model.input_shape}")
                        
                        try:
                            # Ensure model is in evaluation mode
                            import tensorflow as tf
                            
                            # Use threading for non-blocking prediction
                            import threading
                            import queue
                            
                            result_queue = queue.Queue()
                            
                            def predict_async():
                                try:
                                    with tf.device('/CPU:0'):  # Force CPU usage to avoid potential GPU issues
                                        prediction = brain_tumor_model.predict(img_input, verbose=0)
                                    result_queue.put(('success', prediction))
                                except Exception as pred_error:
                                    result_queue.put(('error', pred_error))
                            
                            # Start prediction in background thread
                            pred_thread = threading.Thread(target=predict_async)
                            pred_thread.start()
                            
                            # Wait for result with timeout
                            try:
                                result_type, result_data = result_queue.get(timeout=30)  # 30 second timeout
                                if result_type == 'error':
                                    raise result_data
                                prediction = result_data
                            except queue.Empty:
                                st.error("Prediction timed out. Please try again.")
                                st.stop()
                                
                            st.write(f"Prediction successful, shape: {prediction.shape}")
                        except Exception as pred_error:
                            st.error(f"Error during prediction: {str(pred_error)}")
                            st.exception(pred_error)
                            st.stop()
                        
                        # Handle binary (sigmoid) vs categorical (softmax) output
                        if prediction.shape[-1] == 1:
                            score = float(prediction[0][0])
                            predicted_class_index = 1 if score > 0.5 else 0
                            confidence = score if predicted_class_index == 1 else 1 - score
                        else:
                            predicted_class_index = np.argmax(prediction)
                            confidence = np.max(prediction)

                        class_names = ['No Tumor', 'Tumor Detected']
                        
                        st.metric(label="Confidence", value=f"{confidence*100:.2f}%")
                        inputs = {'image_filename': uploaded_file.name}

                        if predicted_class_index == 1:
                            st.markdown('<div class="result-positive">⚠️ High Risk: The model has detected a potential brain tumor.</div>', unsafe_allow_html=True)
                            add_to_history(patient_name, 'Brain Tumor Detection', inputs, 'Positive', 'High')
                        else:
                            st.markdown('<div class="result-negative">✅ Low Risk: The model did not detect signs of a brain tumor.</div>', unsafe_allow_html=True)
                            add_to_history(patient_name, 'Brain Tumor Detection', inputs, 'Negative', 'Low')
            elif uploaded_file and not patient_name:
                st.warning("Please enter a patient name.")

    # Prediction History Page
    elif selected == 'Prediction History':
        st.markdown("## 📋 Prediction History")
        
        if not st.session_state.prediction_history:
            st.info("No history available. Run some predictions first!")
        else:
            col1, col2, col3, col4 = st.columns([2,2,2,1])
            with col1:
                patient_names = ['All'] + sorted(list(set(e['patient_name'] for e in st.session_state.prediction_history)))
                selected_patient = st.selectbox("Filter by Patient", patient_names)
            with col2:
                pred_types = ['All'] + sorted(list(set(e['type'] for e in st.session_state.prediction_history)))
                selected_type = st.selectbox("Filter by Type", pred_types)
            with col3:
                risk_levels = ['All', 'High', 'Medium', 'Low', 'N/A']
                selected_risk = st.selectbox("Filter by Risk", risk_levels)
            with col4:
                st.write("")
                st.write("")
                if st.button("🗑️ Clear All", type="secondary"):
                    st.session_state.prediction_history = []
                    st.rerun()
            
            filtered = st.session_state.prediction_history
            if selected_patient != 'All': filtered = [e for e in filtered if e['patient_name'] == selected_patient]
            if selected_type != 'All': filtered = [e for e in filtered if e['type'] == selected_type]
            if selected_risk != 'All': filtered = [e for e in filtered if e['risk_level'] == selected_risk]
            
            for entry in reversed(filtered):
                with st.expander(f"**{entry['patient_name']}** - {entry['type']} ({entry['timestamp']}) - **{entry['risk_level']} Risk**"):
                    st.write(f"**Result:** {entry['result']}")
                    st.write("**Inputs:**")
                    st.json(entry['inputs'], expanded=False)

    # Trend Analysis Page
    elif selected == 'Trend Analysis':
        st.markdown("## 📊 Trend Analysis & Progress Monitoring")
        create_trend_charts()

    # Export Data Page
    elif selected == 'Export Data':
        st.markdown("## 💾 Export Data & Reports")
        if not st.session_state.prediction_history:
            st.info("No history available to export.")
        else:
            st.download_button(label="📥 Download History as JSON", data=export_history_json(), file_name="health_history.json", mime="application/json", use_container_width=True)
            st.download_button(label="📥 Download History as CSV", data=export_history_csv(), file_name="health_history.csv", mime="text/csv", use_container_width=True)

    # Health Chatbot page
    elif selected == 'Health Chatbot':
        st.markdown("## 🤖 Health Chatbot - Powered by Poko")
        st.info("This AI chatbot can provide general health information. It is not a substitute for a real doctor.")

        if not DEEPSEEK_API_KEY:
            st.error("⚠️ Chatbot API key not configured. This feature is unavailable.")
            st.stop()

        if "deepseek_client" not in st.session_state:
            st.session_state.deepseek_client = OpenAI(api_key=DEEPSEEK_API_KEY, base_url="https://api.deepseek.com")
            
        for message in st.session_state.chatbot_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if user_prompt := st.chat_input("Ask a health-related question..."):
            st.session_state.chatbot_history.append({"role": "user", "content": user_prompt})
            with st.chat_message("user"): st.markdown(user_prompt)

            with st.chat_message("assistant"):
                with st.spinner("🤖 Thinking..."):
                    try:
                        messages = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chatbot_history]
                        response = st.session_state.deepseek_client.chat.completions.create(model="deepseek-chat", messages=messages)
                        bot_reply = response.choices[0].message.content
                        st.session_state.chatbot_history.append({"role": "assistant", "content": bot_reply})
                        st.markdown(bot_reply)
                    except Exception as e:
                        error_message = f"❌ An error occurred: {e}"
                        st.error(error_message)
                        st.session_state.chatbot_history.append({"role": "assistant", "content": error_message})