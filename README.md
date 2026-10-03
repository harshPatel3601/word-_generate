<div align="center">

# 🧠 AI TextGen Studio: LSTM Language Model Architecture

[![Python](https://img.shields.io/badge/Python-3.11-3776AB.svg?style=flat&logo=python&logoColor=white)](https://www.python.org)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.21-FF6F00.svg?style=flat&logo=tensorflow&logoColor=white)](https://www.tensorflow.org)
[![Django](https://img.shields.io/badge/Django-6.1-092E20.svg?style=flat&logo=django&logoColor=white)](https://www.djangoproject.com)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com)
[![Deployed on Render](https://img.shields.io/badge/Deployed%2 on-Render-46E3B7.svg?style=flat&logo=render&logoColor=white)](https://word-generate.onrender.com)

**[🔴 Live Demo: Try the Model on Render!](https://word-generate.onrender.com)**

</div>

---

## 📖 Overview

This project is an end-to-end Machine Learning web application designed to demonstrate the complete lifecycle of a Natural Language Processing (NLP) model. It features a custom-trained **Long Short-Term Memory (LSTM)** neural network built with TensorFlow/Keras, wrapped in a robust **Django** REST backend, and deployed within a **Dockerized** production environment.

It is specifically engineered to showcase best practices in **MLOps, Model Deployment, and Exploratory Data Analysis (EDA)**.

## ✨ Key Features

- 🤖 **Real-Time Next-Word Prediction**: An interactive frontend where the LSTM model dynamically predicts subsequent words based on user context.
- 🎛️ **Mathematical Creativity Control**: Implements temperature-based Softmax sampling, allowing users to tweak a slider to make the model's output strictly deterministic or wildly creative.
- 📊 **Dataset Analytics Dashboard**: A dedicated EDA page that reads the raw `tokenizer.pkl` binary to visualize the training vocabulary size and graph the Zipf's Law distribution of the corpus using Chart.js.
- 📡 **Inference Telemetry & Monitoring**: All prediction requests are logged to an SQLite database via a custom `PredictionLog` model. The system tracks inference latency, generation confidence, and temperature parameters, accessible via the Django Admin panel.
- 🐳 **Production-Ready Containerization**: Fully packaged with a `Dockerfile`, configured with WhiteNoise for static file serving, and strictly optimized for multi-threaded inference in low-resource cloud environments (like Render).

## 🏗️ System Architecture

```mermaid
graph TD;
    A[Client Browser] -->|AJAX POST /api/predict/| B(Django Views);
    A -->|AJAX GET /api/analytics/| B;
    
    subgraph Django Backend
        B -->|Fetch Model| C{PredictorConfig App};
        C -.->|Loads on Startup| D[(lstm_model.h5)];
        C -.->|Loads on Startup| E[(tokenizer.pkl)];
        B -->|Execute Inference| F[Prediction Service];
        F -->|Record Latency & Output| G[(SQLite Telemetry DB)];
    end
    
    F -->|Return JSON Response| A;
```

## 🚀 Local Installation & Setup

### Option 1: Docker (Recommended)
You can easily spin up the entire application locally using Docker Compose without worrying about Python versions or dependency conflicts.

```bash
# Clone the repository
git clone https://github.com/harshPatel3601/word-_generate.git
cd word-_generate

# Build and start the container
docker-compose up --build
```
The app will be live at `http://localhost:8000`.

### Option 2: Standard Python Environment
```bash
# Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

# Install core requirements
pip install -r requirements.txt

# Run database migrations for the Telemetry Tracker
python manage.py migrate

# Start the development server
python manage.py runserver
```

## 👨‍💻 Author & Motivation

Developed by **Harsh Patel**. 
This project was built as an **internship portfolio piece** to demonstrate proficiency in connecting Deep Learning models to modern web architectures, handling cloud deployments, and implementing crucial MLOps observability features.
