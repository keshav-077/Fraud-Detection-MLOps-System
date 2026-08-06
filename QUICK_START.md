# ⚡ Quick Start Guide

## 🚀 Deploy to Streamlit Cloud in 5 Minutes

### **Option 1: Direct GitHub Deployment (Recommended)**

1. **Create GitHub Repo:**
   ```bash
   # In your project folder
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/fraud-detection-mlops.git
   git push -u origin main
   ```

2. **Deploy on Streamlit:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your repository
   - Main file: `app.py`
   - Click "Deploy"

3. **Done!** Your app will be live in 5-10 minutes 🎉

---

### **Option 2: Local Testing First**

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
streamlit run app.py

# Visit http://localhost:8501
```

---

## 📋 Pre-Deployment Checklist

- [x] ✅ `app.py` exists - Entry point ready
- [x] ✅ `requirements.txt` - Dependencies listed
- [x] ✅ `.streamlit/config.toml` - Configuration ready
- [x] ✅ Model files present - `Src/artifacts/fraud_pipeline.pkl`
- [x] ✅ Pages folder - Multi-page app structure
- [x] ✅ No absolute paths - All paths are relative

**Everything is ready to deploy!** 🚀

---

## 🔧 If You Have Issues

### Issue: Model file too large
**Solution:** Check size:
```bash
dir Src\artifacts\fraud_pipeline.pkl
```
If > 100MB, use Git LFS or external storage.

### Issue: Dependencies fail
**Solution:** Use streamlit-only requirements:
```bash
# Rename current requirements
ren requirements.txt requirements-full.txt

# Use streamlit-specific requirements
ren requirements-streamlit.txt requirements.txt
```

### Issue: Import errors
**Solution:** Check Python version (should be 3.9-3.12)

---

## 📊 What You'll Get

✅ Live web app with your fraud detection model  
✅ Interactive prediction interface  
✅ Model metrics and visualizations  
✅ Multi-page navigation  
✅ Public URL to share  

---

## 🎯 Next Steps After Deployment

1. **Test your app** - Try predictions
2. **Share the URL** - Add to your portfolio/resume
3. **Update README** - Add your deployed app link
4. **Monitor usage** - Check Streamlit Cloud dashboard

---

**Need detailed help? See `STREAMLIT_DEPLOYMENT.md`**
