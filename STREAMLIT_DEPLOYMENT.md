# 🚀 Streamlit Cloud Deployment Guide

## ✅ YES! You can absolutely deploy this on Streamlit Cloud

This project is **100% ready** for Streamlit Cloud deployment. Follow these simple steps:

---

## **Prerequisites**

- ✅ Streamlit Cloud account ([share.streamlit.io](https://share.streamlit.io))
- ✅ GitHub account
- ✅ This project code

---

## **Step-by-Step Deployment**

### **Step 1: Create a GitHub Repository**

1. Go to [github.com](https://github.com) and sign in
2. Click **"New"** to create a new repository
3. Name it: `fraud-detection-mlops` (or any name you prefer)
4. Set to **Public** (required for Streamlit free tier)
5. **Do NOT** initialize with README (we already have one)
6. Click **"Create repository"**

---

### **Step 2: Push Your Code to GitHub**

Open terminal/command prompt in your project folder and run:

```bash
# Navigate to your project folder
cd "c:\Users\keshav\Downloads\Fraud_Detection_MLOps-main\Fraud_Detection_MLOps-main"

# Initialize git repository
git init

# Add all files
git add .

# Commit your files
git commit -m "Initial commit: Fraud Detection MLOps System"

# Add your GitHub repository as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/fraud-detection-mlops.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Important:** Replace `YOUR_USERNAME` with your actual GitHub username!

---

### **Step 3: Deploy on Streamlit Cloud**

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Fill in the deployment form:
   - **Repository**: Select your `fraud-detection-mlops` repository
   - **Branch**: `main`
   - **Main file path**: `app.py`
4. Click **"Advanced settings"** (optional):
   - Python version: `3.12`
   - Secrets: (none needed for this app)
5. Click **"Deploy"**

---

### **Step 4: Wait for Deployment**

- Streamlit will install dependencies from `requirements.txt`
- This may take 5-10 minutes
- You'll see a build log showing progress
- Once complete, your app will be live! 🎉

---

## **Your App URL**

After deployment, your app will be available at:
```
https://YOUR_USERNAME-fraud-detection-mlops-RANDOM.streamlit.app
```

You can customize the URL in Streamlit Cloud settings.

---

## **Deployment Configuration**

### **Files Already Set Up for Streamlit:**

✅ **app.py** - Main entry point (already correct)  
✅ **requirements.txt** - All dependencies listed  
✅ **.streamlit/config.toml** - Streamlit configuration  
✅ **Pages/** - Multi-page app structure  
✅ **Src/** - ML pipeline code  
✅ **Notebooks/artifacts/** - Trained model files  

---

## **Important Notes**

### **✅ What Works on Streamlit Cloud:**
- ✅ All Streamlit features
- ✅ Model loading and inference
- ✅ Interactive UI with multiple pages
- ✅ File uploads and downloads
- ✅ Data visualization
- ✅ Session state management

### **⚠️ What Doesn't Work on Streamlit Cloud:**
- ❌ FastAPI endpoints (deploy separately)
- ❌ MLflow UI (runs locally only)
- ❌ Kubernetes/Docker features (infrastructure only)
- ❌ Prometheus/Grafana monitoring (separate services)

---

## **File Size Considerations**

Streamlit Cloud has limits:
- **GitHub repository**: Max 1GB
- **RAM**: 1GB on free tier
- **Model files**: Should be under 100MB each

### **Check Your Model Size:**
```bash
# Check model file size
dir "Notebooks\artifacts\fraud_pipeline.pkl"
dir "Src\artifacts\fraud_pipeline.pkl"
```

If model files are too large, consider:
1. Using model compression techniques
2. Uploading models to external storage (S3, Google Drive)
3. Downloading models at runtime

---

## **Troubleshooting**

### **Problem: Deployment Fails**

**Solution 1: Check requirements.txt**
- Make sure all packages have compatible versions
- Remove packages not needed for Streamlit (fastapi, uvicorn, prometheus-fastapi-instrumentator)

**Solution 2: Check file paths**
- Streamlit uses Linux file system
- Use forward slashes: `Src/artifacts/model.pkl` not `Src\artifacts\model.pkl`

**Solution 3: Check Python version**
- Streamlit Cloud supports Python 3.9-3.12
- Your app uses 3.12 ✅

### **Problem: Model Not Loading**

**Check the model path in your code:**
```python
# Should be relative paths
model_path = "Src/artifacts/fraud_pipeline.pkl"
# NOT absolute paths like "c:/Users/..."
```

### **Problem: Missing Dependencies**

**Add to requirements.txt if needed:**
```txt
streamlit
pandas
numpy
scikit-learn==1.6.1
imbalanced-learn==0.13.0
seaborn
```

---

## **Streamlit-Only requirements.txt**

If you want to deploy ONLY the Streamlit app (without FastAPI/MLflow extras), create this cleaner `requirements.txt`:

```txt
# Core Streamlit App
streamlit>=1.32.0
pandas>=2.0.0
numpy>=1.24.0

# Machine Learning
scikit-learn==1.6.1
imbalanced-learn==0.13.0

# Visualization
seaborn>=0.13.0
matplotlib>=3.7.0
```

---

## **Optional: Custom Domain**

Once deployed, you can:
1. Go to Streamlit Cloud dashboard
2. Click on your app settings
3. Set a custom URL subdomain
4. Or connect your own domain (paid feature)

---

## **Monitoring Your Deployed App**

Streamlit Cloud provides:
- ✅ Real-time logs
- ✅ Usage analytics
- ✅ Resource monitoring
- ✅ Automatic wake-up (free tier sleeps after inactivity)

---

## **Updating Your Deployed App**

To update your app after deployment:

```bash
# Make your changes
# Then commit and push to GitHub

git add .
git commit -m "Updated model/UI/features"
git push origin main
```

Streamlit will **automatically redeploy** your app within minutes! 🚀

---

## **Free Tier Limits**

| Feature | Free Tier |
|---------|-----------|
| **Apps** | Unlimited public apps |
| **Resources** | 1GB RAM, 1 CPU core |
| **Sleep** | Apps sleep after 7 days of inactivity |
| **Wake-up** | Automatic on visit |
| **Custom domain** | No (upgrade required) |
| **Private repos** | No (upgrade required) |

---

## **Need Help?**

- [Streamlit Documentation](https://docs.streamlit.io/streamlit-cloud)
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [GitHub Issues](https://github.com/streamlit/streamlit/issues)

---

## **Summary Checklist**

- [ ] Create GitHub account (if needed)
- [ ] Create new GitHub repository
- [ ] Push code to GitHub
- [ ] Sign up for Streamlit Cloud
- [ ] Deploy app from Streamlit dashboard
- [ ] Test deployed app
- [ ] Share your app URL! 🎉

---

**🎉 That's it! Your Fraud Detection MLOps app will be live on the internet!**

---

## **Alternative: Local Testing Before Deployment**

Before deploying, test locally:

```bash
# Activate virtual environment
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Streamlit locally
streamlit run app.py
```

Visit `http://localhost:8501` to test your app locally first.

---

**Good luck with your deployment! 🚀**
