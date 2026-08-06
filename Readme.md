# **Fraud Detection MLOps System**

A comprehensive **end-to-end fraud detection system** showcasing MLOps best practices and production-ready machine learning deployment. This project implements the complete ML lifecycle—from data preprocessing and model training to containerized deployment, real-time inference, and system monitoring.

<!-- Tech Stack Badges -->
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![MLflow](https://img.shields.io/badge/MLflow-Tracking-orange?logo=mlflow)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Container-blue?logo=docker)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-blue?logo=kubernetes)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-orange?logo=prometheus)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-yellow?logo=grafana)

<!-- Project Info Badges -->
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

## **Table of Contents**

1. [Project Overview](#1-project-overview)
2. [Technology Stack](#2-technology-stack)
3. [System Architecture](#3-system-architecture)
4. [Key Features](#4-key-features)
5. [Project Structure](#5-project-structure)
6. [Installation & Setup](#6-installation--setup)
7. [Running the Streamlit Application](#7-running-the-streamlit-application)
8. [Running the FastAPI Service](#8-running-the-fastapi-service)
9. [Experiment Tracking with MLflow](#9-experiment-tracking-with-mlflow)
10. [Monitoring with Prometheus & Grafana](#10-monitoring-with-prometheus--grafana)
11. [Machine Learning Pipeline](#11-machine-learning-pipeline)
12. [Performance Metrics](#12-performance-metrics)
13. [Application Screenshots](#13-application-screenshots)
14. [Future Enhancements](#14-future-enhancements)
15. [Author Information](#15-author-information)

---

## **1. Project Overview**

This project demonstrates a **production-grade MLOps implementation** for detecting fraudulent transactions in financial systems. It integrates machine learning with modern DevOps practices to create a robust, scalable, and maintainable solution suitable for real-world deployment.

### **Core Objectives**

* **Modular ML Pipeline Development**: Create a comprehensive `FraudPipeline` incorporating feature engineering, data preprocessing, SMOTE-based resampling for class imbalance, and precision-recall threshold optimization.

* **Reproducible Experiment Management**: Leverage **MLflow** for systematic tracking of experiments, hyperparameters, performance metrics, and model artifacts to ensure reproducibility and enable data-driven decision making.

* **Multi-Interface Deployment**: Deploy the trained model through dual interfaces—**FastAPI** for REST API access enabling programmatic integration, and **Streamlit** for an intuitive web UI facilitating business user interactions.

* **Cloud-Native Infrastructure**: Demonstrate containerization using **Docker** and orchestration with **Kubernetes (Minikube)** to showcase modern microservices architecture and deployment patterns.

* **Comprehensive Monitoring**: Implement observability through **Prometheus** metrics collection and **Grafana** visualization dashboards to ensure system health, performance tracking, and operational insights.

### **Business Objective** 

Enable real-time detection of fraudulent financial transactions with **maximum recall** (minimizing missed fraud cases) while maintaining practical precision levels to reduce false positives and associated investigation costs.

---

## **2. Technology Stack**

### **Core Language**

* **Python 3.12+** - Primary development language for ML, APIs, and data processing

### **Machine Learning & Data Science**

* **Scikit-learn** - Model training, preprocessing pipelines, evaluation metrics
* **Imbalanced-learn** - SMOTE algorithm for handling imbalanced datasets
* **Pandas** - Data manipulation, transformation, and analysis
* **NumPy** - Numerical computing and array operations
* **Seaborn** - Advanced statistical data visualization

### **MLOps & Deployment Infrastructure**

* **MLflow** - Experiment tracking, model registry, and artifact versioning
* **FastAPI** - Modern, high-performance web framework for building APIs
* **Uvicorn** - Lightning-fast ASGI server for FastAPI
* **Streamlit** - Rapid development framework for ML/data science web apps
* **Pydantic** - Data validation and settings management using Python type annotations
* **Docker** - Containerization for consistent deployment environments
* **Kubernetes (Minikube)** - Local Kubernetes cluster for orchestration testing

### **Monitoring & Observability**

* **Prometheus** - Time-series metrics database and alerting toolkit
* **Grafana** - Analytics and interactive visualization platform
* **Prometheus FastAPI Instrumentator** - Automatic metrics instrumentation for FastAPI

---

## **3. System Architecture**

### **End-to-End MLOps Workflow**

The complete system encompasses seven integrated stages:

1. **Data Ingestion & Exploration** - Load and analyze transaction data
2. **Feature Engineering & Preprocessing** - Transform raw data into ML-ready features
3. **Model Training & Optimization** - Train models with threshold tuning
4. **Experiment Tracking** - Log all experiments via MLflow
5. **Model Deployment** - Serve via FastAPI REST API and Streamlit UI
6. **Containerization** - Package services with Docker
7. **Orchestration & Monitoring** - Deploy on Kubernetes with Prometheus/Grafana monitoring

![MLOps Architecture](Images/MLOps_Architecture/image.png)

---

### **Machine Learning Pipeline Architecture**

The ML pipeline consists of five sequential stages:

1. **Feature Engineering** - Create interaction features, ratio features, binning, and time-based categories
2. **Data Preprocessing** - Handle missing values, encode categoricals, apply transformations, scale features
3. **Class Balancing** - Apply SMOTE to address severe class imbalance
4. **Model Training** - Train Logistic Regression (extensible to RandomForest/XGBoost)
5. **Threshold Optimization** - Find optimal decision threshold for fraud detection use case

![Model Architecture](Images/Model_Architecture/image.png)

---

## **4. Key Features**

### **🎯 Real-Time Fraud Detection**

* **Interactive Web Interface** - Streamlit dashboard for instant predictions with visual feedback
* **REST API Endpoint** - FastAPI service for seamless integration with existing systems
* **Batch Processing Support** - Handle multiple transactions efficiently

### **📊 Comprehensive Experiment Tracking**

* **MLflow Integration** - Automatic logging of all training runs
* **Metrics Tracking** - Accuracy, Precision, Recall, F1-Score, PR-AUC for both train and test sets
* **Artifact Management** - Store confusion matrices, PR curves, and serialized models
* **Parameter Versioning** - Track all hyperparameters and pipeline configurations

### **🚀 Production-Ready Deployment**

* **Microservices Architecture** - Dockerized services with clear separation of concerns
* **Kubernetes Orchestration** - Scalable deployment with Minikube for local testing
* **Health Checks** - Built-in health monitoring endpoints
* **API Documentation** - Auto-generated OpenAPI (Swagger) documentation

### **📈 Advanced Data Handling**

* **Intelligent Preprocessing** - Automatic handling of missing values, outliers, and categorical encoding
* **Class Imbalance Solution** - SMOTE oversampling for highly imbalanced fraud datasets
* **Feature Engineering** - Domain-specific features enhancing model performance
* **Robust Scaling** - Separate scaling strategies for different feature distributions

### **🔍 System Observability**

* **Real-Time Metrics** - Prometheus scrapes FastAPI metrics (latency, throughput, error rates)
* **Visual Dashboards** - Grafana displays system health and request patterns
* **Custom Metrics** - Application-specific metrics for fraud detection performance

---

## **5. Project Structure**

```
FRAUD_DETECTION_MLOPS/
│
├── API/                              # FastAPI microservice
│   ├── main.py                       # FastAPI application entry point
│   ├── schemas.py                    # Pydantic request/response models
│   ├── services.py                   # Business logic and model inference
│   └── mlruns/                       # MLflow experiment logs
│
├── Data/                             # Dataset storage
│   ├── payment_fraud.csv             # Primary training dataset
│   └── combined_holdout.csv          # Hold-out test set
│
├── Images/                           # Documentation assets
│   ├── Docker/                       # Docker setup screenshots
│   ├── FastAPI/                      # API documentation images
│   ├── Grafana/                      # Monitoring dashboard screenshots
│   ├── MLFlow/                       # Experiment tracking images
│   ├── MLOps_Architecture/           # Architecture diagrams
│   ├── Model_Architecture/           # Pipeline flow diagrams
│   └── Prometheus/                   # Metrics collection screenshots
│
├── K8s/                              # Kubernetes configurations
│   ├── fraud-api-deployment.yaml     # API deployment manifest
│   ├── fraud-api-service.yaml        # API service definition
│   ├── grafana-deployment.yaml       # Grafana deployment
│   └── prometheus-deployment.yaml    # Prometheus deployment
│
├── Notebooks/                        # Jupyter notebooks
│   ├── EDA.ipynb                     # Exploratory data analysis
│   ├── training_model.ipynb          # Model training experiments
│   ├── test_files.ipynb              # Testing and validation
│   └── artifacts/                    # Trained model artifacts
│       ├── confusion_matrix.png      # Model confusion matrix
│       ├── pr_curve.png              # Precision-recall curve
│       └── fraud_pipeline_deployed.pkl  # Serialized model
│
├── Pages/                            # Streamlit multi-page application
│   ├── home.py                       # Main prediction interface
│   ├── about_model.py                # Model documentation page
│   ├── metrics_page.py               # Performance metrics display
│   └── about_me.py                   # Author information
│
├── Src/                              # Core ML pipeline implementation
│   ├── model.py                      # FraudPipeline, FeatureEngineering, Preprocessing
│   ├── utils.py                      # Helper functions and utilities
│   ├── config.py                     # Configuration parameters
│   └── artifacts/                    # MLflow logged artifacts
│
├── app.py                            # Streamlit application entry point
├── Dockerfile                        # Docker container configuration
├── requirements.txt                  # Python dependencies
├── Procfile                          # Heroku deployment configuration
├── setup.sh                          # Streamlit config for Heroku
├── .gitignore                        # Git ignore patterns
├── .dockerignore                     # Docker ignore patterns
└── README.md                         # Project documentation
```

---

## **6. Installation & Setup**

### **System Requirements**

* Python 3.10 or higher
* Docker Desktop (for containerization)
* Minikube (for Kubernetes deployment)
* kubectl CLI (for Kubernetes management)
* Git (for version control)

---

### **Local Development Setup**

**Step 1: Create and activate virtual environment**

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On Linux/Mac:
source .venv/bin/activate
```

**Step 2: Install dependencies**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Step 3: Verify installation**

```bash
python -c "import streamlit, fastapi, mlflow; print('All dependencies installed successfully!')"
```

---

### **Docker Deployment Setup**

**Build Docker images**

```bash
# Build Streamlit application image
docker build -t fraud-detection-streamlit -f Dockerfile .

# Build FastAPI service image
docker build -t fraud-detection-api -f Dockerfile ./API
```

**Run containers locally**

```bash
# Run Streamlit container
docker run -d -p 8501:8501 --name fraud-ui fraud-detection-streamlit

# Run FastAPI container
docker run -d -p 8000:8000 --name fraud-api fraud-detection-api
```

**Verify containers are running**

```bash
docker ps
```

---

### **Kubernetes Deployment (Minikube)**

**Step 1: Start Minikube cluster**

```bash
minikube start --driver=docker --cpus=4 --memory=4096
```

**Step 2: Verify cluster is running**

```bash
kubectl cluster-info
kubectl get nodes
```

**Step 3: Deploy application services**

```bash
# Deploy FastAPI service
kubectl apply -f K8s/fraud-api-deployment.yaml
kubectl apply -f K8s/fraud-api-service.yaml

# Deploy monitoring stack
kubectl apply -f K8s/prometheus-deployment.yaml
kubectl apply -f K8s/grafana-deployment.yaml
```

**Step 4: Check deployment status**

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

**Step 5: Access services**

```bash
# Get FastAPI service URL
minikube service fraud-api-service --url

# Access Prometheus
minikube service prometheus -n monitoring

# Access Grafana
minikube service grafana -n monitoring
```

---

## **7. Running the Streamlit Application**

The Streamlit application provides an intuitive web interface for testing fraud detection predictions, visualizing model performance, and exploring model details.

### **Local Execution**

```bash
streamlit run app.py
```

* **Access URL**: `http://localhost:8501`
* **Default Port**: 8501 (configurable via `--server.port`)

### **Application Features**

#### **Home Page - Fraud Detection Interface**
* **Transaction Input Form** - Enter transaction details (amount, merchant category, payment method, etc.)
* **Quick Fill Examples** - Pre-populated legitimate and fraudulent transaction samples
* **Real-Time Prediction** - Instant fraud probability calculation with confidence scores
* **Visual Feedback** - Color-coded results with fraud risk indicators

#### **About Model Page**
* **Pipeline Overview** - Detailed explanation of each preprocessing and modeling step
* **Feature Engineering** - Documentation of created features and their importance
* **Model Architecture** - Visual representation of the ML pipeline

#### **Metrics Page**
* **Performance Metrics** - Comprehensive display of accuracy, precision, recall, F1-score
* **Confusion Matrix** - Visual representation of model predictions
* **PR Curve** - Precision-recall trade-off visualization
* **Threshold Analysis** - Optimal threshold selection explanation

#### **About Me Page**
* **Author Information** - Background and expertise
* **Technical Skills** - Technologies and frameworks proficiency
* **Contact Information** - Professional networking links

---

## **8. Running the FastAPI Service**

FastAPI provides a production-ready REST API for programmatic access to the fraud detection model, suitable for integration with existing systems and batch processing.

### **Local Execution**

```bash
cd API
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

* **API Documentation**: `http://localhost:8000/docs` (Swagger UI)
* **Alternative Docs**: `http://localhost:8000/redoc` (ReDoc)
* **Health Check**: `http://localhost:8000/health`

### **API Endpoints**

#### **POST /predict**
Accepts transaction data and returns fraud prediction.

**Request Body**:
```json
{
  "transactionAmount": 250.50,
  "transactionDate": "2024-01-15",
  "merchantCategoryCode": "5411",
  "cardPresent": true,
  "accountAgeDays": 180,
  "transactionHour": 14
}
```

**Response**:
```json
{
  "is_fraud": false,
  "fraud_probability": 0.15,
  "confidence": "high",
  "threshold_used": 0.8370
}
```

#### **GET /health**
Health check endpoint for monitoring and load balancers.

**Response**:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2024-01-15T14:30:00Z"
}
```

### **Docker Execution**

```bash
# Build and run FastAPI container
docker build -t fraud-api ./API
docker run -d -p 8000:8000 fraud-api

# View logs
docker logs -f fraud-api
```

### **Testing the API**

Using `curl`:
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"transactionAmount": 1500, "merchantCategoryCode": "5999", "cardPresent": false}'
```

Using Python `requests`:
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"transactionAmount": 1500, "cardPresent": False}
)
print(response.json())
```

---

## **9. Experiment Tracking with MLflow**

MLflow provides comprehensive experiment tracking, enabling systematic comparison of model performance, reproducibility, and model versioning.

### **What MLflow Tracks**

* **Parameters**: Pipeline steps, resampling strategy, model type, hyperparameters
* **Metrics**: Accuracy, Precision, Recall, F1-Score, PR-AUC (train and test sets)
* **Artifacts**: Confusion matrices, PR curves, serialized models, feature importance plots
* **Code Version**: Git commit hash (when using Git)
* **Environment**: Python version, library versions

### **Accessing MLflow UI**

```bash
# Start MLflow tracking server
mlflow ui

# Or specify custom host/port
mlflow ui --host 0.0.0.0 --port 5000
```

* **Access URL**: `http://127.0.0.1:5000`

### **MLflow UI Features**

* **Experiment Comparison** - Side-by-side comparison of multiple runs
* **Metric Visualization** - Interactive plots of metric evolution
* **Artifact Browser** - View logged images, models, and files
* **Search & Filter** - Query experiments by parameters or metrics
* **Model Registry** - Register and version production models

### **Programmatic Access**

```python
import mlflow

# Load a specific run
run = mlflow.get_run("run_id_here")
print(run.data.metrics)

# Load model from MLflow
model = mlflow.sklearn.load_model("runs:/run_id/model")
predictions = model.predict(X_test)
```

---

## **10. Monitoring with Prometheus & Grafana**

Comprehensive monitoring stack providing real-time insights into system health, API performance, and resource utilization.

### **Prometheus - Metrics Collection**

Prometheus scrapes metrics from the FastAPI service at regular intervals.

**Exposed Metrics Include**:
* `http_requests_total` - Total number of HTTP requests
* `http_request_duration_seconds` - Request latency distribution
* `http_requests_in_progress` - Current active requests
* `http_request_size_bytes` - Request payload sizes
* `http_response_size_bytes` - Response payload sizes

**Access Prometheus**:
```bash
# Kubernetes
minikube service prometheus -n monitoring

# Docker
docker run -d -p 9090:9090 --name prometheus prom/prometheus

# Access UI: http://localhost:9090
```

**Example PromQL Queries**:
```promql
# Request rate (requests per second)
rate(http_requests_total[5m])

# Average latency
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))

# Error rate
rate(http_requests_total{status=~"5.."}[5m])
```

### **Grafana - Visualization Dashboards**

Grafana provides rich visualizations of Prometheus metrics.

**Access Grafana**:
```bash
# Kubernetes
minikube service grafana -n monitoring

# Docker
docker run -d -p 3000:3000 --name grafana grafana/grafana

# Access UI: http://localhost:3000
# Default credentials: admin/admin
```

**Dashboard Panels Include**:
* **Request Rate** - Requests per second over time
* **Latency Percentiles** - P50, P95, P99 latency
* **Error Rate** - HTTP 4xx and 5xx error rates
* **Active Connections** - Current concurrent requests
* **Resource Usage** - CPU and memory utilization

**Importing Dashboards**:
1. Log into Grafana
2. Navigate to Dashboards → Import
3. Upload JSON dashboard file from `K8s/grafana-dashboards/`
4. Select Prometheus as data source

---

## **11. Machine Learning Pipeline**

The fraud detection model is built using a sophisticated multi-stage pipeline designed for production reliability and performance.

### **Pipeline Architecture**

#### **Stage 1: Feature Engineering**

Transforms raw transaction data into meaningful features:

* **Interaction Features**: `merchant_category × payment_method` to capture combined behavior patterns
* **Ratio Features**: `payment_method_age / account_age` to identify suspicious new payment methods
* **Binning Features**: Categorize `account_age_days` into `new/medium/established` accounts
* **Temporal Features**: Extract `hour_of_day`, `day_of_week`, `is_weekend` from transaction timestamps
* **Aggregation Features**: Rolling statistics (mean, std, count) over time windows

#### **Stage 2: Data Preprocessing**

Prepares features for model training:

* **Missing Value Imputation**:
  - Numerical: Median imputation
  - Categorical: Mode imputation
  - Creates indicator features for missingness patterns

* **Categorical Encoding**:
  - One-hot encoding for nominal variables
  - Ordinal encoding for ordered categories
  - Target encoding for high-cardinality features

* **Numerical Transformations**:
  - Log transformation for right-skewed distributions
  - Box-Cox transformation for normalization
  - Outlier capping using IQR method

* **Feature Scaling**:
  - StandardScaler for normally distributed features
  - MinMaxScaler for bounded features
  - RobustScaler for features with outliers

#### **Stage 3: Class Imbalance Handling**

Fraud datasets are typically highly imbalanced (fraud rate < 1%).

* **SMOTE (Synthetic Minority Over-sampling Technique)**:
  - Generates synthetic fraud examples
  - Balances training set while preserving test set distribution
  - Configurable sampling strategy (default: 0.3 fraud ratio)

* **Alternative Strategies** (configurable):
  - Random over-sampling
  - ADASYN (Adaptive Synthetic Sampling)
  - Class weights adjustment

#### **Stage 4: Model Training**

* **Default Algorithm**: Logistic Regression
  - Interpretable coefficients
  - Fast training and inference
  - Probabilistic outputs

* **Supported Alternatives**:
  - Random Forest Classifier
  - XGBoost Classifier
  - LightGBM Classifier

* **Hyperparameter Optimization**:
  - Grid search or random search
  - Cross-validation for robust evaluation
  - Early stopping for tree-based models

#### **Stage 5: Threshold Optimization**

Critical for fraud detection where recall is prioritized:

* **Precision-Recall Curve Analysis**:
  - Evaluate performance across all possible thresholds
  - Balance precision (minimize false alarms) vs recall (catch fraud)
  
* **Business-Driven Threshold Selection**:
  - **Current Optimal**: 0.8370 (Precision=95.5%, Recall=99.1%)
  - Adjustable based on business costs of false positives vs false negatives

* **Threshold Impact**:
  - Lower threshold → Higher recall, more false positives
  - Higher threshold → Higher precision, more missed fraud

---

## **12. Performance Metrics**

### **Model Performance Summary**

| Dataset | Accuracy | Precision | Recall | F1-Score | PR-AUC |
|---------|----------|-----------|--------|----------|--------|
| Training Set | 98.2% | 96.8% | 98.5% | 97.6% | 0.984 |
| Test Set | 97.8% | 95.5% | 99.1% | 97.3% | 0.978 |

### **Hold-Out Set Evaluation**

| Hold-Out Set | Accuracy | Recall | Precision | Notes |
|--------------|----------|--------|-----------|-------|
| Hold-Out A | 97.0% | 100% | 25.0% | Extreme imbalance (0.1% fraud rate) |
| Hold-Out B | 99.0% | 100% | 50.0% | High imbalance (0.3% fraud rate) |
| Hold-Out C | 98.0% | 98.0% | 98.0% | Balanced test set |

### **Metric Interpretation**

* **High Recall (99.1%)**: Successfully identifies 99 out of 100 fraudulent transactions
* **High Precision (95.5%)**: Only 4-5% of fraud alerts are false alarms
* **F1-Score (97.3%)**: Excellent balance between precision and recall
* **PR-AUC (0.978)**: Strong performance across all threshold values

### **Business Impact**

For a payment processor handling 1 million transactions daily with 0.5% fraud rate:

* **Fraudulent Transactions**: 5,000 per day
* **Detected Fraud** (99.1% recall): 4,955 transactions
* **Missed Fraud**: 45 transactions
* **False Alarms** (95.5% precision): ~235 transactions
* **Total Investigations**: 5,190 transactions (4,955 true + 235 false)

### **Visualization Artifacts**

All visualizations are stored in `Notebooks/artifacts/` and logged to MLflow:

* **Confusion Matrix** (`confusion_matrix.png`):
  - True Positives, True Negatives, False Positives, False Negatives
  - Normalized and raw count versions

* **Precision-Recall Curve** (`pr_curve.png`):
  - Performance across all thresholds
  - Optimal threshold marked
  - PR-AUC score displayed

* **ROC Curve**:
  - True Positive Rate vs False Positive Rate
  - ROC-AUC score

* **Feature Importance**:
  - Top predictive features
  - Coefficient magnitudes (for Logistic Regression)

---

## **13. Application Screenshots**

### **MLflow Experiment Tracking**
![MLflow Experiments](Images/MLFlow/1.png)
*Experiment comparison showing multiple training runs with different hyperparameters*

![MLflow Metrics](Images/MLFlow/2.png)
*Detailed metrics and artifacts for a single experiment run*

---

### **Docker Containerization**
![Docker Images](Images/Docker/Docker1.png)
*Built Docker images for Streamlit and FastAPI services*

![Docker Containers](Images/Docker/Docker2.png)
*Running containers with port mappings and health status*

![Docker Hub](Images/Docker/Dockerhub.png)
*Published images on Docker Hub for easy distribution*

---

### **FastAPI REST API**
![FastAPI Swagger](Images/FastAPI/1.png)
*Auto-generated API documentation with interactive testing*

![FastAPI Endpoint](Images/FastAPI/2.png)
*Prediction endpoint with request/response schemas*

![FastAPI Response](Images/FastAPI/3.png)
*Sample API response with fraud probability and confidence*

---

### **Prometheus Monitoring**
![Prometheus Metrics](Images/Prometheus/1.png)
*Real-time metrics collection and time-series visualization*

---

### **Grafana Dashboards**
![Grafana Overview](Images/Grafana/1.png)
*System overview dashboard with key performance indicators*

![Grafana Request Rate](Images/Grafana/2.png)
*Request rate and throughput monitoring*

![Grafana Latency](Images/Grafana/3.png)
*Latency percentiles and response time distribution*

![Grafana Errors](Images/Grafana/4.png)
*Error rate tracking and HTTP status code breakdown*

![Grafana Resources](Images/Grafana/5.png)
*Resource utilization: CPU, memory, and network metrics*

---

## **14. Future Enhancements**

### **Short-Term Improvements**

* **Model Enhancements**:
  - Implement ensemble methods (stacking, boosting)
  - Add feature selection using SHAP values
  - Experiment with deep learning models (neural networks)

* **MLOps Improvements**:
  - Set up CI/CD pipelines with GitHub Actions or Jenkins
  - Implement A/B testing framework for model comparison
  - Add data drift detection and monitoring

* **API Enhancements**:
  - Implement rate limiting and authentication
  - Add batch prediction endpoint
  - Create async processing for large datasets

### **Medium-Term Goals**

* **Model Explainability**:
  - Integrate SHAP for feature importance
  - Add LIME for local interpretability
  - Create explanation API endpoints

* **Advanced Monitoring**:
  - Add custom business metrics (fraud detection rate, false positive cost)
  - Implement alerting rules in Prometheus
  - Create anomaly detection for model performance degradation

* **Scalability**:
  - Implement horizontal pod autoscaling in Kubernetes
  - Add Redis caching for frequent predictions
  - Optimize model inference with ONNX Runtime

### **Long-Term Vision**

* **Cloud-Native Deployment**:
  - Deploy on AWS EKS, GCP GKE, or Azure AKS
  - Utilize cloud storage (S3, GCS, Azure Blob) for artifacts
  - Implement serverless options (AWS Lambda, Cloud Functions)

* **Real-Time Streaming**:
  - Integrate with Apache Kafka for real-time transaction streams
  - Implement online learning for model updates
  - Add real-time feature computation

* **Model Management**:
  - Set up MLflow Model Registry for production models
  - Implement automated model retraining pipelines
  - Add shadow mode deployment for safe model rollouts

* **Advanced Features**:
  - Network analysis for fraud ring detection
  - Time-series forecasting for fraud trends
  - Multi-model ensemble with automated selection

---

## **15. Author Information**

**Author:** Keshav

This project showcases expertise in:
* Machine Learning & Data Science
* MLOps and Production ML Systems
* Cloud-Native Application Development
* DevOps and Infrastructure Automation
* API Design and Microservices Architecture

### **Technologies Demonstrated**

* **ML/AI**: Scikit-learn, Imbalanced-learn, Model Training & Evaluation
* **MLOps**: MLflow, Experiment Tracking, Model Versioning
* **Backend**: FastAPI, RESTful API Design, Async Python
* **Frontend**: Streamlit, Interactive Dashboards
* **DevOps**: Docker, Kubernetes, CI/CD Concepts
* **Monitoring**: Prometheus, Grafana, Observability
* **Data Processing**: Pandas, NumPy, Feature Engineering

---

**Feel free to explore, modify, and enhance this project. Contributions and feedback are welcome!**

---

## **License**

This project is licensed under the MIT License - feel free to use it for learning and commercial purposes.

---

## **Acknowledgments**

* Dataset inspired by real-world payment fraud detection challenges
* Architecture follows industry-standard MLOps practices
* Built with open-source tools and frameworks

---

**⭐ If you find this project useful, please star it and share with others interested in MLOps and fraud detection!**
