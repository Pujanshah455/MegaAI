import streamlit as st
import pandas as pd
import numpy as np
from textblob import TextBlob
import re
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import base64

# Configure page
st.set_page_config(
    page_title="Sentiment Analysis Tool",
    page_icon="📊",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .reportview-container {
        background-color: #0a0a0a;
        color: #ffffff;
    }
    .sidebar .sidebar-content {
        background-color: #1a1a1a;
    }
    .stButton>button {
        background-color: #667eea;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stTextInput>div>div>input {
        background-color: #2a2a2a;
        color: white;
        border: 1px solid #667eea;
    }
    .sentiment-positive {
        color: #00ff7f;
        font-weight: bold;
    }
    .sentiment-negative {
        color: #ff4500;
        font-weight: bold;
    }
    .sentiment-neutral {
        color: #87ceeb;
        font-weight: bold;
    }
    h1, h2, h3 {
        color: #667eea;
    }
    .metric-card {
        background-color: #1e1e1e;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Title and description
st.title("📊 Sentiment Analysis Tool")
st.markdown("---")

# Sidebar
st.sidebar.title("⚙️ Settings")
analysis_type = st.sidebar.radio(
    "Analysis Type",
    ["Single Text", "Batch Analysis"]
)

# Initialize session state
if 'results' not in st.session_state:
    st.session_state.results = []

# Function to analyze sentiment
def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    
    if polarity > 0.1:
        sentiment = "Positive"
        color_class = "sentiment-positive"
    elif polarity < -0.1:
        sentiment = "Negative"
        color_class = "sentiment-negative"
    else:
        sentiment = "Neutral"
        color_class = "sentiment-neutral"
        
    return {
        "text": text,
        "polarity": round(polarity, 3),
        "subjectivity": round(subjectivity, 3),
        "sentiment": sentiment,
        "color_class": color_class
    }

# Function to create word cloud
def create_wordcloud(text_list):
    # Combine all texts
    all_text = " ".join(text_list)
    
    # Clean text
    all_text = re.sub(r'http\S+', '', all_text)  # Remove URLs
    all_text = re.sub(r'[^a-zA-Z\s]', '', all_text)  # Remove special characters
    
    # Create word cloud
    wordcloud = WordCloud(
        width=800, 
        height=400, 
        background_color='#0a0a0a',
        colormap='viridis'
    ).generate(all_text)
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    plt.tight_layout()
    return fig

# Single Text Analysis
if analysis_type == "Single Text":
    st.subheader("🔍 Single Text Analysis")
    user_input = st.text_area("Enter text to analyze:", height=150)
    
    if st.button("Analyze Sentiment"):
        if user_input:
            with st.spinner("Analyzing..."):
                result = analyze_sentiment(user_input)
                
                # Display results
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Sentiment", result['sentiment'])
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col2:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Polarity", result['polarity'])
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col3:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    st.metric("Subjectivity", result['subjectivity'])
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col4:
                    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                    if result['sentiment'] == "Positive":
                        st.metric("Mood", "😊 Happy")
                    elif result['sentiment'] == "Negative":
                        st.metric("Mood", "😞 Sad")
                    else:
                        st.metric("Mood", "😐 Neutral")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Detailed explanation
                st.subheader("📝 Detailed Analysis")
                st.write("**Polarity:** Ranges from -1 (negative) to 1 (positive)")
                st.write("**Subjectivity:** Ranges from 0 (objective) to 1 (subjective)")
                
                # Add to session state
                st.session_state.results.append(result)
        else:
            st.warning("Please enter some text to analyze!")

# Batch Analysis
else:
    st.subheader("📁 Batch Analysis")
    uploaded_file = st.file_uploader("Upload CSV file with 'text' column", type=["csv"])
    
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            
            if 'text' not in df.columns:
                st.error("CSV file must contain a 'text' column!")
            else:
                st.success(f"Uploaded file with {len(df)} rows")
                
                if st.button("Analyze All Texts"):
                    with st.spinner("Analyzing all texts..."):
                        results = []
                        for idx, row in df.iterrows():
                            result = analyze_sentiment(str(row['text']))
                            results.append(result)
                        
                        # Convert to DataFrame
                        results_df = pd.DataFrame(results)
                        
                        # Display summary statistics
                        st.subheader("📈 Analysis Summary")
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                            st.metric("Total Texts", len(results_df))
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        with col2:
                            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                            positive_count = len(results_df[results_df['sentiment'] == 'Positive'])
                            st.metric("Positive", f"{positive_count} ({positive_count/len(results_df)*100:.1f}%)")
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        with col3:
                            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
                            negative_count = len(results_df[results_df['sentiment'] == 'Negative'])
                            st.metric("Negative", f"{negative_count} ({negative_count/len(results_df)*100:.1f}%)")
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Sentiment distribution chart
                        st.subheader("📊 Sentiment Distribution")
                        sentiment_counts = results_df['sentiment'].value_counts()
                        
                        fig, ax = plt.subplots(figsize=(8, 5))
                        bars = ax.bar(sentiment_counts.index, sentiment_counts.values, 
                                     color=['#00ff7f' if x == 'Positive' else '#ff4500' if x == 'Negative' else '#87ceeb' for x in sentiment_counts.index])
                        ax.set_xlabel('Sentiment')
                        ax.set_ylabel('Count')
                        ax.set_title('Sentiment Distribution')
                        
                        # Add value labels on bars
                        for bar in bars:
                            height = bar.get_height()
                            ax.annotate(f'{int(height)}',
                                       xy=(bar.get_x() + bar.get_width() / 2, height),
                                       xytext=(0, 3),
                                       textcoords="offset points",
                                       ha='center', va='bottom')
                        
                        st.pyplot(fig)
                        
                        # Polarity distribution
                        st.subheader("📉 Polarity Distribution")
                        fig2, ax2 = plt.subplots(figsize=(10, 5))
                        ax2.hist(results_df['polarity'], bins=30, color='#667eea', alpha=0.7)
                        ax2.set_xlabel('Polarity')
                        ax2.set_ylabel('Frequency')
                        ax2.set_title('Distribution of Polarity Scores')
                        ax2.axvline(x=0, color='red', linestyle='--', alpha=0.7)
                        st.pyplot(fig2)
                        
                        # Word cloud
                        st.subheader("☁️ Word Cloud")
                        wordcloud_fig = create_wordcloud(results_df['text'].tolist())
                        st.pyplot(wordcloud_fig)
                        
                        # Display detailed results
                        st.subheader("📋 Detailed Results")
                        st.dataframe(results_df)
                        
                        # Download button
                        csv = results_df.to_csv(index=False)
                        b64 = base64.b64encode(csv.encode()).decode()
                        href = f'<a href="data:file/csv;base64,{b64}" download="sentiment_analysis_results.csv">📥 Download Results CSV</a>'
                        st.markdown(href, unsafe_allow_html=True)
                        
                        # Update session state
                        st.session_state.results.extend(results)
                        
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")

# History section
if st.session_state.results:
    st.subheader("🕒 Analysis History")
    history_df = pd.DataFrame(st.session_state.results)
    st.dataframe(history_df[['text', 'sentiment', 'polarity', 'subjectivity']].tail(10))

# Instructions
st.sidebar.markdown("---")
st.sidebar.subheader("ℹ️ Instructions")
st.sidebar.markdown("""
**Single Text Analysis:**
1. Enter text in the text area
2. Click "Analyze Sentiment"
3. View results instantly

**Batch Analysis:**
1. Upload a CSV file with a 'text' column
2. Click "Analyze All Texts"
3. View comprehensive analysis and charts
""")