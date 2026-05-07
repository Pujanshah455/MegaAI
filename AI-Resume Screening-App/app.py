# you need to install all these in your terminal
# pip install streamlit
# pip install scikit-learn
# pip install python-docx
# pip install PyPDF2


import streamlit as st
import pickle
import docx  # Extract text from Word file
import PyPDF2  # Extract text from PDF
import re
import spacy
import nltk
from collections import Counter

# Download required NLTK data (uncomment if needed)
# nltk.download('punkt')
# nltk.download('stopwords')
# nltk.download('wordnet')

# Define skill keywords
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

# Load pre-trained model and TF-IDF vectorizer (ensure these are saved earlier)
svc_model = pickle.load(open('clf.pkl', 'rb'))  # Example file name, adjust as needed
tfidf = pickle.load(open('tfidf.pkl', 'rb'))  # Example file name, adjust as needed
le = pickle.load(open('encoder.pkl', 'rb'))  # Example file name, adjust as needed


# Function to clean resume text
def cleanResume(txt):
    cleanText = re.sub('http\S+\s', ' ', txt)
    cleanText = re.sub('RT|cc', ' ', cleanText)
    cleanText = re.sub('#\S+\s', ' ', cleanText)
    cleanText = re.sub('@\S+', '  ', cleanText)
    cleanText = re.sub('[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', cleanText)
    cleanText = re.sub(r'[^\x00-\x7f]', ' ', cleanText)
    cleanText = re.sub('\s+', ' ', cleanText)
    return cleanText


# Function to extract text from PDF
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ''
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text


# Function to extract text from DOCX
def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ''
    for paragraph in doc.paragraphs:
        text += paragraph.text + '\n'
    return text


# Function to extract text from TXT with explicit encoding handling
def extract_text_from_txt(file):
    # Try using utf-8 encoding for reading the text file
    try:
        text = file.read().decode('utf-8')
    except UnicodeDecodeError:
        # In case utf-8 fails, try 'latin-1' encoding as a fallback
        text = file.read().decode('latin-1')
    return text


# Function to handle file upload and extraction
def handle_file_upload(uploaded_file):
    file_extension = uploaded_file.name.split('.')[-1].lower()
    if file_extension == 'pdf':
        text = extract_text_from_pdf(uploaded_file)
    elif file_extension == 'docx':
        text = extract_text_from_docx(uploaded_file)
    elif file_extension == 'txt':
        text = extract_text_from_txt(uploaded_file)
    else:
        raise ValueError("Unsupported file type. Please upload a PDF, DOCX, or TXT file.")
    return text


# Function to extract skills from resume text
def extract_skills(text):
    text_lower = text.lower()
    found_skills = []
    
    for skill in SKILL_KEYWORDS:
        if skill in text_lower:
            found_skills.append(skill)
    
    # Remove duplicates while preserving order
    unique_skills = []
    for skill in found_skills:
        if skill not in unique_skills:
            unique_skills.append(skill)
    
    return unique_skills

# Function to extract contact information
def extract_contact_info(text):
    # Extract email
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, text)
    email = emails[0] if emails else "Not found"
    
    # Extract phone number
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    phones = re.findall(phone_pattern, text)
    phone = phones[0] if phones else "Not found"
    
    # Extract name (first line or first sentence that looks like a name)
    lines = text.split('\n')
    name = lines[0].strip() if lines else "Not found"
    
    return name, email, phone

# Function to calculate ATS score
def calculate_ats_score(text, skills):
    score = 0
    
    # Skills presence (40 points)
    if len(skills) > 0:
        score += min(len(skills) * 2, 40)
    
    # Contact information (15 points)
    name, email, phone = extract_contact_info(text)
    if email != "Not found":
        score += 10
    if phone != "Not found":
        score += 5
    
    # Resume length (20 points)
    word_count = len(text.split())
    if 300 <= word_count <= 800:
        score += 20
    elif 200 <= word_count < 300 or 800 < word_count <= 1000:
        score += 10
    
    # Keywords from job category (25 points)
    category_keywords = []
    for keywords in JOB_CATEGORY_KEYWORDS.values():
        category_keywords.extend(keywords)
    
    keyword_matches = 0
    text_lower = text.lower()
    for keyword in category_keywords:
        if keyword in text_lower:
            keyword_matches += 1
    
    score += min(keyword_matches, 25)
    
    # Cap the score at 100
    return min(score, 100)

# Function to predict job category based on skills and keywords
def predict_job_category(text, skills):
    category_scores = {}
    
    # Calculate scores for each category based on keyword matches
    for category, keywords in JOB_CATEGORY_KEYWORDS.items():
        score = 0
        text_lower = text.lower()
        
        # Count matches for this category
        for keyword in keywords:
            if keyword in text_lower:
                score += 1
        
        # Boost score if skills from this category are found
        for skill in skills:
            if skill in keywords:
                score += 2
        
        category_scores[category] = score
    
    # Return the category with the highest score
    if category_scores:
        return max(category_scores, key=category_scores.get)
    else:
        return "General"

# Function to predict the category of a resume using the original model
def pred_original(input_resume):
    # Preprocess the input text (e.g., cleaning, etc.)
    cleaned_text = cleanResume(input_resume)

    # Vectorize the cleaned text using the same TF-IDF vectorizer used during training
    vectorized_text = tfidf.transform([cleaned_text])

    # Convert sparse matrix to dense
    vectorized_text = vectorized_text.toarray()

    # Prediction
    predicted_category = svc_model.predict(vectorized_text)

    # get name of predicted category
    predicted_category_name = le.inverse_transform(predicted_category)

    return predicted_category_name[0]  # Return the category name

# Function to perform comprehensive resume analysis
def analyze_resume(input_resume):
    # Extract skills
    skills = extract_skills(input_resume)
    
    # Extract contact information
    name, email, phone = extract_contact_info(input_resume)
    
    # Calculate ATS score
    ats_score = calculate_ats_score(input_resume, skills)
    
    # Predict job category based on our keyword matching
    job_category = predict_job_category(input_resume, skills)
    
    # Also get the original model prediction
    original_category = pred_original(input_resume)
    
    # Create a text preview
    text_preview = input_resume[:300] + "..." if len(input_resume) > 300 else input_resume
    
    return {
        "name": name,
        "email": email,
        "phone": phone,
        "skills": skills,
        "skillCount": len(skills),
        "atsScore": ats_score,
        "jobCategory": job_category,
        "originalCategory": original_category,
        "textPreview": text_preview
    }


# Streamlit app layout
def main():
    st.set_page_config(page_title="Resume Category Prediction", page_icon="📄", layout="wide")

    st.title("🤖 AI Resume Screening & Analysis Tool")
    st.markdown("Upload a resume in PDF, TXT, or DOCX format for comprehensive analysis including job category prediction, skills extraction, and ATS scoring.")

    # File upload section
    uploaded_file = st.file_uploader("Upload a Resume", type=["pdf", "docx", "txt"])

    if uploaded_file is not None:
        # Extract text from the uploaded file
        try:
            resume_text = handle_file_upload(uploaded_file)
            st.write("Successfully extracted the text from the uploaded resume.")

            # Display extracted text (optional)
            if st.checkbox("Show extracted text", False):
                st.text_area("Extracted Resume Text", resume_text, height=300)

            # Perform comprehensive resume analysis
            st.subheader("Resume Analysis Results")
            analysis = analyze_resume(resume_text)
            
            # Display results in an enhanced format
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(label="ATS Score", value=f"{analysis['atsScore']}/100")
            with col2:
                st.metric(label="Skills Found", value=analysis['skillCount'])
            with col3:
                st.metric(label="Job Category", value=analysis['jobCategory'])
            
            st.markdown(f"### 🏷️ **Predicted Job Category: {analysis['jobCategory']}**")
            
            st.markdown(f"**Original Model Prediction:** {analysis['originalCategory']}")
            
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 🧠 Skills Identified")
                if analysis['skills']:
                    skills_str = ", ".join(analysis['skills'])
                    st.markdown(f"**{skills_str}**")
                else:
                    st.markdown("*No specific skills detected*")
            
            with col2:
                st.markdown("### 📞 Contact Information")
                st.markdown(f"**Name:** {analysis['name']}  ")
                st.markdown(f"**Email:** {analysis['email']}  ")
                st.markdown(f"**Phone:** {analysis['phone']}  ")
            
            st.markdown("### 📄 Resume Preview")
            st.text_area("", analysis['textPreview'], height=200)

        except Exception as e:
            st.error(f"Error processing the file: {str(e)}")


if __name__ == "__main__":
    main()
