# 🚀 MegaAI Launch Guide

## Overview

This guide explains how to launch and access all 8 AI tools integrated in the MegaAI system. Each tool runs independently and can be accessed from the main landing page.

---

## 🛠️ Available Tools

| # | Tool Name | Port | Technology | Description |
|---|-----------|------|------------|-------------|
| 1 | **Health Assistant** | 8501 | Streamlit | Predict diabetes, heart disease, and Parkinson's |
| 2 | **Spam Detection** | 8502 | Streamlit | SMS spam detection with ML |
| 3 | **Resume Screening** | 8503 | Streamlit | Resume category prediction |
| 4 | **Stock Price Predictor** | 8504 | Streamlit | Stock price prediction with multiple models |
| 5 | **Image Caption Generator** | 8505 | Streamlit | AI-powered image captioning |
| 6 | **Scholar Assistant** | 8506 | Streamlit | Research paper analysis and Q&A |
| 7 | **Diet & Recipe Assistant** | 8507 | Streamlit | Personalized diet and recipe recommendations |
| 8 | **Finance Advisor** | N/A | HTML | Budget planner and investment calculator |

Additionally, the **Flask API Server** runs on port 5000 for backend services.

---

## 📋 Quick Start

### Method 1: One-Click Launch (Recommended)

1. **Double-click** `launch_megaai.bat`
2. Wait for all tools to start (takes 10-30 seconds)
3. Open `index.html` in your browser
4. Click on any tool card to launch it

### Method 2: Manual Python Launch

```bash
# Navigate to project directory
cd c:\Users\shahp\Downloads\MegaAI_FullStack

# Run the launcher
python launch_all_tools.py
```

---

## 🌐 How to Use

### Step 1: Start All Tools

Run the launcher using one of the methods above. You should see output like:

```
============================================================
🌟 MegaAI Tool Launcher
============================================================

🚀 Launching Health Assistant on port 8501...
✅ Health Assistant started successfully at http://localhost:8501
🚀 Launching Spam Detection on port 8502...
✅ Spam Detection started successfully at http://localhost:8502
...
```

### Step 2: Open the Landing Page

- Open `index.html` in your browser
- You'll see all 8 tool cards on the landing page

### Step 3: Launch Individual Tools

Simply **click on any tool card** to launch it:

- **Streamlit apps** (Tools 1-7): Open in a new browser tab
- **Finance Advisor** (Tool 8): Opens in the same window (has back button)

---

## 🔧 Troubleshooting

### Problem: "Tool might not be running"

**Solution:**
- Make sure you've run `launch_megaai.bat` or `python launch_all_tools.py`
- Wait 10-30 seconds for all tools to fully start
- Check the console window for any error messages

### Problem: Port already in use

**Solution:**
```bash
# Windows: Find and kill process using port
netstat -ano | findstr :8501
taskkill /PID <process_id> /F
```

### Problem: Module not found errors

**Solution:**
```bash
# Install all required dependencies
pip install -r requirements_api.txt
pip install streamlit
```

### Problem: Popup blocked

**Solution:**
- Allow popups for `file://` or your local server
- Or right-click the tool card → "Open in new tab"
- Or use the URL from the confirmation dialog

---

## 📁 Project Structure

```
MegaAI_FullStack/
├── index.html                     # Main landing page
├── script.js                      # Navigation & tool launcher
├── styles.css                     # Styling
├── launch_all_tools.py           # Python launcher script
├── launch_megaai.bat             # Windows batch launcher
├── api_server.py                 # Flask backend API
│
├── AI Health assitant/
│   └── app.py                    # Port 8501
├── AI-Spam Detection/
│   └── spam_detection_app.py     # Port 8502
├── AI-Resume Screening-App/
│   └── app.py                    # Port 8503
├── AI Stock Price Prediction/
│   └── stock_predictor.py        # Port 8504
├── Image Caption Generator/
│   └── app.py                    # Port 8505
├── scholar_assistant.py          # Port 8506
├── diet_recipe_assistant.py      # Port 8507
└── AI Finance Advisor/
    └── financer_advicer.html     # Standalone HTML
```

---

## ⚡ Performance Tips

1. **First Launch**: May take longer as models are loaded
2. **Keep Console Open**: Don't close the launcher console window
3. **Browser**: Use Chrome/Edge for best compatibility
4. **RAM**: Image Caption Generator requires ~2GB RAM

---

## 🛑 Stopping All Tools

### Option 1: Using the Console
Press `Ctrl+C` in the launcher console window

### Option 2: Close Console
Simply close the console window (all tools will stop)

---

## 🔗 Direct Access URLs

If you prefer to access tools directly:

| Tool | URL |
|------|-----|
| Health Assistant | http://localhost:8501 |
| Spam Detection | http://localhost:8502 |
| Resume Screening | http://localhost:8503 |
| Stock Predictor | http://localhost:8504 |
| Image Caption | http://localhost:8505 |
| Scholar Assistant | http://localhost:8506 |
| Diet Recipe | http://localhost:8507 |
| API Server | http://localhost:5000 |

---

## 💡 Tips & Tricks

1. **Bookmark the Landing Page**: Save `index.html` location for quick access
2. **Keyboard Navigation**: Press Tab to navigate cards, Enter to launch
3. **Multiple Instances**: You can have multiple tools open simultaneously
4. **Mobile Access**: On local network, use `http://<your-ip>:8501` etc.

---

## 📞 Support

If you encounter issues:

1. Check the console output for error messages
2. Ensure all dependencies are installed
3. Verify Python version (3.8+ required)
4. Check that ports 8501-8507 and 5000 are available

---

## 🎉 Enjoy MegaAI!

You now have a unified AI system with 8 powerful tools accessible from a single landing page!
