# 📦 MegaAI Requirements Guide

## Available Requirements Files

### 1. **requirements.txt** (RECOMMENDED)
**Full installation with all dependencies**

```bash
pip install -r requirements.txt
```

**Includes:**
- ✅ All 8 AI tools fully supported
- ✅ Deep learning libraries (PyTorch, Transformers)
- ✅ Image Caption Generator (BLIP, CLIP, ViT models)
- ✅ Advanced NLP capabilities
- ✅ Complete functionality

**Installation time:** 5-15 minutes  
**Disk space:** ~3-5 GB

---

### 2. **requirements-minimal.txt**
**Lightweight installation (excludes deep learning)**

```bash
pip install -r requirements-minimal.txt
```

**Includes:**
- ✅ Health Assistant
- ✅ Spam Detection
- ✅ Resume Screening
- ✅ Stock Price Predictor
- ✅ Scholar Assistant
- ✅ Diet & Recipe Assistant
- ✅ Finance Advisor
- ❌ Image Caption Generator (requires PyTorch)

**Installation time:** 2-5 minutes  
**Disk space:** ~500 MB

---

### 3. **requirements_api.txt** (Existing)
**Backend API only**

```bash
pip install -r requirements_api.txt
```

**For:** Flask API server only

---

## 🚀 Quick Installation

### Option 1: One-Click Install (Windows)
```bash
Double-click: install_requirements.bat
```

### Option 2: Manual Install
```bash
# Full installation
pip install -r requirements.txt

# OR minimal installation
pip install -r requirements-minimal.txt
```

---

## 📋 What Each Tool Needs

| Tool | Core Dependencies |
|------|------------------|
| 🏥 Health Assistant | pandas, numpy, scikit-learn, streamlit |
| 📩 Spam Detection | scikit-learn, joblib, streamlit |
| 📄 Resume Screening | PyPDF2, python-docx, scikit-learn, streamlit |
| 📈 Stock Predictor | yfinance, ta, plotly, scikit-learn, streamlit |
| 🖼️ Image Caption | **torch, transformers**, pillow, streamlit |
| 📚 Scholar Assistant | PyPDF2, nltk, scikit-learn, streamlit |
| 🍽️ Diet & Recipe | pandas, streamlit |
| 💰 Finance Advisor | None (pure HTML/JS) |
| 🔧 Flask API | flask, flask-cors, scikit-learn |

---

## 🎯 Recommended Installation Path

### For Complete Experience:
```bash
1. pip install -r requirements.txt
2. Wait for installation (5-15 minutes)
3. Run: launch_megaai.bat
4. Enjoy all 8 tools!
```

### For Quick Start (without Image Caption):
```bash
1. pip install -r requirements-minimal.txt
2. Wait for installation (2-5 minutes)
3. Run: launch_megaai.bat
4. Use 7 out of 8 tools!
```

---

## 🔧 Troubleshooting

### Installation Fails

**Problem:** PyTorch installation fails
```bash
# Solution: Use CPU-only version
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

**Problem:** Out of memory during installation
```bash
# Solution: Install one package at a time
pip install streamlit
pip install flask
pip install scikit-learn
# ... etc
```

**Problem:** Slow download
```bash
# Solution: Use a mirror (China)
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# Or (US)
pip install -r requirements.txt --index-url https://pypi.org/simple
```

---

## 📊 Installation Comparison

| Aspect | Full (requirements.txt) | Minimal |
|--------|------------------------|---------|
| All Tools Working | ✅ Yes | ⚠️ 7/8 |
| Installation Time | 5-15 min | 2-5 min |
| Disk Space | 3-5 GB | 500 MB |
| RAM Needed | 4 GB+ | 2 GB+ |
| GPU Support | ✅ Yes | ❌ No |
| Image Caption | ✅ Yes | ❌ No |

---

## 🎓 Dependencies Explained

### Web Frameworks
- **streamlit** - UI for 7 tools
- **flask** - Backend API server

### Machine Learning
- **scikit-learn** - Traditional ML models
- **torch** - Deep learning (Image Caption only)
- **transformers** - Pre-trained models (Image Caption only)

### Data Processing
- **pandas** - Data manipulation
- **numpy** - Numerical computing

### Visualization
- **plotly** - Interactive charts (Stock Predictor)
- **matplotlib** - Static plots

### Document Processing
- **PyPDF2** - PDF reading (Resume, Scholar)
- **python-docx** - Word documents

### Stock Market
- **yfinance** - Stock data download
- **ta** - Technical indicators

---

## 💡 Pro Tips

1. **Use Virtual Environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **Update Dependencies**
```bash
pip install --upgrade -r requirements.txt
```

3. **Check Installed Versions**
```bash
pip list
```

4. **Export Your Environment**
```bash
pip freeze > my-requirements.txt
```

---

## 🆘 Need Help?

### Check Installation
```bash
python test_tools_accessibility.py
```

### Verify Specific Package
```bash
python -c "import streamlit; print(streamlit.__version__)"
```

### Reinstall Everything
```bash
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

---

## ✅ Ready to Go!

After installation:
1. ✅ Run `launch_megaai.bat`
2. ✅ Open `index.html`
3. ✅ Click any tool to launch
4. ✅ Enjoy MegaAI! 🚀

---

**Questions?** See [LAUNCH_GUIDE.md](LAUNCH_GUIDE.md) for more details.
