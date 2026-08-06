import streamlit as st

def about_me_page():
    # Title
    st.title("👨‍💻 About Me - Keshav")

    # Intro
    st.markdown("""
    Hi! I'm **Keshav**, a passionate **AI/ML Engineer** with expertise in building **end-to-end machine learning products** 
    and specializing in **MLOps and Machine Learning**.  
    
    
    I enjoy transforming ideas into production-ready solutions using modern AI tools and frameworks.
    
    ---
    """)

    # Technical Skills
    st.subheader("⚡ Technical Skills")
    st.markdown("""
    - **Languages:** Python, SQL  
    - **Developer Tools:** Git, GitHub, Docker, FastAPI, Flask  
    - **ML & Data Science:** Machine Learning Algorithms, Data Analysis, Scikit-learn, Pandas, NumPy  
    - **MLOps & Deployment:** Docker, MLflow, Kubernetes, Prometheus, Grafana, FastAPI, Streamlit
    
    ---
    """)

    # Projects Section
    st.subheader("🚀 Featured Projects")
    st.markdown("""
    - **Fraud Detection MLOps Pipeline** – End-to-end fraud detection system with MLOps best practices including 
      experiment tracking, model deployment, containerization, and monitoring.
    
    ---
    """)

    # Contact info removed - add your own if needed
    st.subheader("🌐 Connect with Me")
    st.markdown("""
    Feel free to reach out for collaboration opportunities!
    """)
