<div align="center">

# 🛡️ Fraud Detection MLOps System

### *Next-Generation Financial Fraud Detection with Production-Grade MLOps*

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=1000&color=F75C7E&center=true&vCenter=true&width=600&lines=Real-Time+Fraud+Detection;Machine+Learning+%2B+MLOps;99%25+Recall+Rate;Production-Ready+System" alt="Typing SVG" />

---

### 🚀 **Live Demo**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)]([https://share.streamlit.io](https://fraud-detection-mlops-system-0000.streamlit.app/))
[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/keshav-077/Fraud-Detection-MLOps-System)

---

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MLflow-0078D4?style=for-the-badge&logo=mlflow&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" />
  <img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
</p>

---

### 📊 **Performance Metrics**

<table align="center">
<tr>
<td align="center">
<img src="https://img.shields.io/badge/Accuracy-97.8%25-success?style=for-the-badge" /><br/>
<sub><b>Test Accuracy</b></sub>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Recall-99.1%25-success?style=for-the-badge" /><br/>
<sub><b>Fraud Detection</b></sub>
</td>
<td align="center">
<img src="https://img.shields.io/badge/Precision-95.5%25-success?style=for-the-badge" /><br/>
<sub><b>Low False Alarms</b></sub>
</td>
<td align="center">
<img src="https://img.shields.io/badge/F1--Score-97.3%25-success?style=for-the-badge" /><br/>
<sub><b>Balanced Performance</b></sub>
</td>
</tr>
</table>

---

</div>

## 🎯 **What Makes This Special?**

<table>
<tr>
<td width="50%">

### 🧠 **Intelligent ML Pipeline**
- Advanced feature engineering with interaction features
- SMOTE-based class imbalance handling
- Precision-recall threshold optimization
- Multi-stage preprocessing pipeline

</td>
<td width="50%">

### 🚀 **Production-Ready Deployment**
- Dockerized microservices architecture
- Kubernetes orchestration (Minikube)
- FastAPI REST endpoints
- Streamlit interactive dashboard

</td>
</tr>
<tr>
<td width="50%">

### 📈 **Complete MLOps Stack**
- MLflow experiment tracking
- Model versioning & registry
- Automated logging of metrics & artifacts
- Reproducible training pipelines

</td>
<td width="50%">

### 🔍 **Real-Time Monitoring**
- Prometheus metrics collection
- Grafana visualization dashboards
- Health check endpoints
- Performance analytics

</td>
</tr>
</table>

---

## 🏗️ **System Architecture**

<div align="center">

```mermaid
graph TB
    A[📊 Transaction Data] --> B[🔧 Feature Engineering]
    B --> C[📊 Preprocessing Pipeline]
    C --> D[⚖️ SMOTE Resampling]
    D --> E[🤖 Model Training]
    E --> F[🎯 Threshold Optimization]
    F --> G[💾 MLflow Tracking]
    G --> H[🚀 FastAPI Service]
    H --> I[🌐 Streamlit UI]
    H --> J[📊 Prometheus Metrics]
    J --> K[📈 Grafana Dashboards]
    
    style A fill:#e1f5ff
    style E fill:#fff3e1
    style H fill:#e8f5e9
    style I fill:#f3e5f5
    style K fill:#ffe5e5
```

</div>

---

## ✨ **Key Features**

<div align="center">

| Feature | Description | Status |
|:-------:|:------------|:------:|
| 🎯 **Real-Time Predictions** | Instant fraud detection with confidence scores | ✅ |
| 📊 **Interactive Dashboard** | Multi-page Streamlit application | ✅ |
| 🔌 **REST API** | FastAPI endpoints with OpenAPI docs | ✅ |
| 📈 **Experiment Tracking** | Complete MLflow integration | ✅ |
| 🐳 **Containerization** | Docker images for all services | ✅ |
| ☸️ **Orchestration** | Kubernetes manifests ready | ✅ |
| 📊 **Monitoring** | Prometheus + Grafana stack | ✅ |
| 🔄 **CI/CD Ready** | Structured for automation | ✅ |

</div>

---

## 🚀 **Quick Start**

<details>
<summary><b>🐳 Using Docker (Recommended)</b></summary>

```bash
# Clone the repository
git clone https://github.com/keshav-077/Fraud-Detection-MLOps-System.git
cd Fraud-Detection-MLOps-System

# Build and run with Docker Compose
docker-compose up -d

# Access services
# Streamlit UI: http://localhost:8501
# FastAPI: http://localhost:8000/docs
# MLflow: http://localhost:5000
```

</details>

<details>
<summary><b>💻 Local Development</b></summary>

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Streamlit app
streamlit run app.py

# In another terminal, run FastAPI
cd API
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

</details>

<details>
<summary><b>☸️ Kubernetes Deployment</b></summary>

```bash
# Start Minikube
minikube start --driver=docker --cpus=4 --memory=4096

# Deploy services
kubectl apply -f K8s/

# Access services
minikube service fraud-api-service
minikube service prometheus -n monitoring
minikube service grafana -n monitoring
```

</details>

---

## 📁 **Project Structure**

```
🛡️ Fraud-Detection-MLOps-System/
│
├── 📱 API/                          # FastAPI microservice
│   ├── main.py                      # API entry point
│   ├── schemas.py                   # Pydantic models
│   └── services.py                  # Business logic
│
├── 📊 Data/                         # Datasets
│   ├── payment_fraud.csv            # Training data
│   └── combined_holdout.csv         # Test data
│
├── 🎨 Pages/                        # Streamlit pages
│   ├── home.py                      # 🏠 Prediction interface
│   ├── about_model.py               # ℹ️ Model details
│   ├── metrics_page.py              # 📊 Performance metrics
│   └── about_me.py                  # 👨‍💻 Author info
│
├── 🧠 Src/                          # ML pipeline
│   ├── model.py                     # FraudPipeline implementation
│   ├── utils.py                     # Helper functions
│   ├── config.py                    # Configuration
│   └── artifacts/                   # Trained models
│
├── ☸️ K8s/                          # Kubernetes manifests
│   ├── fraud-api-deployment.yaml
│   ├── prometheus-deployment.yaml
│   └── grafana-deployment.yaml
│
├── 📓 Notebooks/                    # Jupyter notebooks
│   ├── EDA.ipynb                    # Exploratory analysis
│   ├── training_model.ipynb         # Model training
│   └── artifacts/                   # Saved artifacts
│
├── 🐳 Dockerfile                    # Container configuration
├── 📋 requirements.txt              # Python dependencies
├── 🚀 app.py                        # Streamlit entry point
└── 📖 README.md                     # This file
```

---

## 🧪 **Machine Learning Pipeline**

<div align="center">

```mermaid
flowchart LR
    A[Raw Data] --> B[Feature Engineering]
    B --> C{Missing Values?}
    C -->|Yes| D[Imputation]
    C -->|No| E[Encoding]
    D --> E
    E --> F[Scaling]
    F --> G{Imbalanced?}
    G -->|Yes| H[SMOTE]
    G -->|No| I[Model Training]
    H --> I
    I --> J[Threshold Tuning]
    J --> K[Model Evaluation]
    K --> L[MLflow Logging]
    L --> M[Deployment]
    
    style A fill:#e3f2fd
    style H fill:#fff9c4
    style I fill:#f3e5f5
    style M fill:#c8e6c9
```

</div>

### **Pipeline Stages:**

<table>
<tr>
<td width="20%" align="center">

**1️⃣**<br/>
**Feature Engineering**

</td>
<td width="80%">

- Interaction features (`category × payment_method`)
- Ratio features (`payment_method_age / account_age`)
- Temporal features (hour, day, weekend)
- Binning features (account age categories)

</td>
</tr>

<tr>
<td width="20%" align="center">

**2️⃣**<br/>
**Preprocessing**

</td>
<td width="80%">

- Missing value imputation (median for numerical, mode for categorical)
- One-hot encoding for categorical variables
- Log transformation for skewed distributions
- StandardScaler + MinMaxScaler for feature scaling

</td>
</tr>

<tr>
<td width="20%" align="center">

**3️⃣**<br/>
**Resampling**

</td>
<td width="80%">

- SMOTE (Synthetic Minority Over-sampling Technique)
- Addresses severe class imbalance (~0.5% fraud rate)
- Generates synthetic fraud samples
- Maintains test set distribution

</td>
</tr>

<tr>
<td width="20%" align="center">

**4️⃣**<br/>
**Model Training**

</td>
<td width="80%">

- Logistic Regression (default, interpretable)
- Support for RandomForest, XGBoost, LightGBM
- Cross-validation for robust evaluation
- Hyperparameter tuning

</td>
</tr>

<tr>
<td width="20%" align="center">

**5️⃣**<br/>
**Optimization**

</td>
<td width="80%">

- Precision-Recall curve analysis
- Business-driven threshold selection
- **Optimal threshold: 0.8370** (Precision=95.5%, Recall=99.1%)
- Configurable based on business costs

</td>
</tr>
</table>

---

## 📊 **Performance Analysis**

### **📈 Training vs Test Performance**

<div align="center">

| Dataset | Accuracy | Precision | Recall | F1-Score | PR-AUC |
|:-------:|:--------:|:---------:|:------:|:--------:|:------:|
| **Training** | 98.2% | 96.8% | 98.5% | 97.6% | 0.984 |
| **Test** | **97.8%** | **95.5%** | **99.1%** | **97.3%** | **0.978** |

</div>

### **🎯 Business Impact**

For a payment processor handling **1 million daily transactions** with **0.5% fraud rate**:

<div align="center">

```
📊 Daily Volume: 1,000,000 transactions
🚨 Actual Fraud: 5,000 cases
✅ Detected Fraud: 4,955 cases (99.1% recall)
❌ Missed Fraud: 45 cases
⚠️ False Alarms: 235 cases (4.5% false positive rate)
📋 Total Investigations: 5,190 cases
💰 Fraud Caught: 99.1% of all fraudulent transactions
```

</div>

### **📉 Confusion Matrix**

<div align="center">

|  | Predicted: Legitimate | Predicted: Fraud |
|:---:|:---:|:---:|
| **Actual: Legitimate** | ✅ True Negative<br/>994,765 | ❌ False Positive<br/>235 |
| **Actual: Fraud** | ❌ False Negative<br/>45 | ✅ True Positive<br/>4,955 |

</div>

---

## 🛠️ **Tech Stack Deep Dive**

### **🐍 Backend & ML**

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.6.1-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.24+-013243?style=flat-square&logo=numpy&logoColor=white)
![Imbalanced-Learn](https://img.shields.io/badge/Imbalanced--Learn-0.13-FF6F00?style=flat-square)

</div>

### **🚀 Deployment & API**

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-009688?style=flat-square&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-0.27+-499848?style=flat-square)
![Pydantic](https://img.shields.io/badge/Pydantic-2.0+-E92063?style=flat-square&logo=pydantic&logoColor=white)

</div>

### **🐳 DevOps & Infrastructure**

<div align="center">

![Docker](https://img.shields.io/badge/Docker-24.0+-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-1.28+-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-2.17+-0194E2?style=flat-square&logo=mlflow&logoColor=white)

</div>

### **📊 Monitoring**

<div align="center">

![Prometheus](https://img.shields.io/badge/Prometheus-2.48+-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-10.0+-F46800?style=flat-square&logo=grafana&logoColor=white)

</div>

---

## 📸 **System Screenshots**

<details open>
<summary><b>🎨 Streamlit Application</b></summary>

<div align="center">

### 🏠 Home - Prediction Interface
*Interactive form for real-time fraud detection*

### ℹ️ About Model
*Detailed ML pipeline visualization*

### 📊 Metrics Dashboard
*Performance metrics and visualizations*

</div>

</details>

<details>
<summary><b>🔌 FastAPI Documentation</b></summary>

<div align="center">

### 📖 Swagger UI
*Auto-generated API documentation*

### 🧪 Interactive Testing
*Try API endpoints directly from browser*

</div>

</details>

<details>
<summary><b>📈 MLflow Tracking</b></summary>

<div align="center">

### 🔬 Experiment Comparison
*Side-by-side comparison of training runs*

### 📊 Metrics Visualization
*Interactive plots and artifact browser*

</div>

</details>

<details>
<summary><b>📊 Monitoring Dashboards</b></summary>

<div align="center">

### 🎯 Prometheus Metrics
*Real-time metrics collection*

### 📈 Grafana Dashboards
*System health and performance visualization*

</div>

</details>

---

## 🔌 **API Reference**

### **Endpoints**

<details>
<summary><b>POST /predict</b> - Get fraud prediction</summary>

**Request:**
```json
{
  "transactionAmount": 250.50,
  "merchantCategory": "5411",
  "paymentMethod": "credit_card",
  "accountAgeDays": 180,
  "cardPresent": true,
  "transactionHour": 14
}
```

**Response:**
```json
{
  "is_fraud": false,
  "fraud_probability": 0.15,
  "confidence": "high",
  "threshold_used": 0.8370,
  "timestamp": "2024-01-15T14:30:00Z"
}
```

</details>

<details>
<summary><b>GET /health</b> - Health check</summary>

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_version": "1.0.0",
  "uptime_seconds": 3600
}
```

</details>

<details>
<summary><b>GET /metrics</b> - Prometheus metrics</summary>

**Response:**
```
# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total{method="POST",endpoint="/predict"} 1523

# HELP http_request_duration_seconds HTTP request latency
# TYPE http_request_duration_seconds histogram
http_request_duration_seconds_bucket{le="0.1"} 1450
```

</details>

---

## 🔮 **Future Roadmap**

<table>
<tr>
<td width="33%" align="center">

### 🎯 **Phase 1: Q2 2024**

- [ ] Model explainability (SHAP/LIME)
- [ ] A/B testing framework
- [ ] Enhanced feature store
- [ ] Real-time drift detection

</td>
<td width="33%" align="center">

### 🚀 **Phase 2: Q3 2024**

- [ ] Cloud deployment (AWS/GCP/Azure)
- [ ] CI/CD pipelines (GitHub Actions)
- [ ] Automated retraining
- [ ] Multi-model ensemble

</td>
<td width="33%" align="center">

### 🌟 **Phase 3: Q4 2024**

- [ ] Real-time streaming (Kafka)
- [ ] Deep learning models
- [ ] Graph-based fraud detection
- [ ] Mobile app integration

</td>
</tr>
</table>

---

## 📚 **Documentation**

<div align="center">

| Resource | Description | Link |
|:--------:|:------------|:----:|
| 📖 **User Guide** | Complete usage documentation | [View](./docs/user-guide.md) |
| 🔧 **API Docs** | FastAPI documentation | [View](http://localhost:8000/docs) |
| 📊 **MLflow UI** | Experiment tracking | [View](http://localhost:5000) |
| 🎨 **Streamlit App** | Web interface | [View](http://localhost:8501) |

</div>

---

## 🤝 **Contributing**

Contributions are welcome! Here's how you can help:

<table>
<tr>
<td width="50%">

### 🐛 **Found a Bug?**
- Open an issue with detailed description
- Include steps to reproduce
- Share error logs if available

</td>
<td width="50%">

### ✨ **Have an Idea?**
- Open a feature request
- Explain the use case
- Discuss implementation approach

</td>
</tr>
<tr>
<td width="50%">

### 🔧 **Want to Code?**
- Fork the repository
- Create a feature branch
- Submit a pull request

</td>
<td width="50%">

### 📖 **Improve Docs?**
- Fix typos and errors
- Add examples and tutorials
- Translate to other languages

</td>
</tr>
</table>

---

## 📄 **License**

<div align="center">

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

</div>

---

## 👨‍💻 **Author**

<div align="center">

### **Keshav**

*AI/ML Engineer | MLOps Specialist | Full-Stack Developer*

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-keshav--077-181717?style=for-the-badge&logo=github)](https://github.com/keshav-077)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:contact@example.com)

<br/>

*Building production-ready ML systems | Passionate about MLOps & AI*

</div>

---

## 🌟 **Acknowledgments**

<div align="center">

Special thanks to the open-source community for these amazing tools:

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/-Scikit--Learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![FastAPI](https://img.shields.io/badge/-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/-Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/-Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![MLflow](https://img.shields.io/badge/-MLflow-0194E2?style=flat-square&logo=mlflow&logoColor=white)
![Prometheus](https://img.shields.io/badge/-Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/-Grafana-F46800?style=flat-square&logo=grafana&logoColor=white)

</div>

---

## 📊 **Stats**

<div align="center">

![GitHub repo size](https://img.shields.io/github/repo-size/keshav-077/Fraud-Detection-MLOps-System?style=for-the-badge)
![GitHub language count](https://img.shields.io/github/languages/count/keshav-077/Fraud-Detection-MLOps-System?style=for-the-badge)
![GitHub top language](https://img.shields.io/github/languages/top/keshav-077/Fraud-Detection-MLOps-System?style=for-the-badge)
![GitHub last commit](https://img.shields.io/github/last-commit/keshav-077/Fraud-Detection-MLOps-System?style=for-the-badge)

</div>

---

<div align="center">

### ⭐ **If you find this project useful, please give it a star!** ⭐

<br/>

**Made with ❤️ by Keshav**

<br/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=100&section=footer" width="100%"/>

</div>
