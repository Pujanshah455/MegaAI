# 🚀 Installing Dependencies for New Tools

## 📋 New Tools Added
1. **Sentiment Analysis Tool** - Analyzes text sentiment (positive/negative/neutral)


## 🧩 New Dependencies Required

### For Sentiment Analysis:
- `textblob>=0.17.1` - For sentiment analysis
- `wordcloud>=1.9.2` - For word cloud visualization



## 🛠️ Installation Instructions

### Option 1: Automatic Installation (Recommended)
Run the updated installation script:
```bash
install_requirements.bat
```

### Option 2: Manual Installation
Install the new dependencies manually:
```bash
pip install textblob>=0.17.1
pip install deep-translator>=1.11.4
pip install wordcloud>=1.9.2
pip install speechrecognition>=3.8.1
pip install pyttsx3>=2.90
pip install pyaudio>=0.2.11
```

## 🔧 Post-Installation Setup

### Download TextBlob Corpora
After installing textblob, you need to download the required corpora:
```bash
python -m textblob.download_corpora
```

## ✅ Verification

To verify that everything is working correctly:

1. Run the test script:
```bash
python test_new_tools.py
```

2. Expected output:
```
==========================================
MegaAI - New Tools Test Script
==========================================

Testing Sentiment Analysis Tool...
✅ TextBlob imported successfully
✅ Sentiment analysis working. Polarity: 0.5



Testing Streamlit App Imports...
✅ Sentiment Analysis app file exists and appears to be a Streamlit app


==========================================
Test Summary:
Passed: 2/2
🎉 All tests passed! The new tools are ready to use.
==========================================
```

## 🚀 Launching the New Tools

1. Start all tools:
```bash
launch_megaai.bat
```

2. Open the main interface:
```
enhanced_index.html
```

3. The new tools will be available in the "Utility" category:
- **Sentiment Analysis** - Port 8509


## 📝 Notes

- The first time you run the sentiment analysis tool, it may take a moment to download the required language data

- Both tools are fully integrated with the existing MegaAI interface

## 🆘 Troubleshooting

### ImportError: No module named 'textblob'
```bash
pip install textblob
python -m textblob.download_corpora
```

### ImportError: No module named 'deep_translator'
```bash
pip install deep-translator>=1.11.4
```

### Connection errors with translation service
- Ensure you have an active internet connection
- Some networks may block the translation API

If you continue to experience issues, please check the MegaAI documentation or contact support.