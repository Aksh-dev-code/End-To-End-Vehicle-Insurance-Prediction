# 🚗 End-to-End Vehicle Insurance Prediction

An end-to-end Machine Learning project for predicting vehicle insurance outcomes using a **modular ML pipeline**, **MongoDB**, **DVC**, **FastAPI**, and **Docker**.

## 🛠️ Tech Stack

* **Python**
* **Scikit-learn** – Machine Learning
* **MongoDB** – Data storage and ingestion
* **DVC** – Data and model versioning
* **FastAPI** – Model serving and API development
* **HTML** – Web interface
* **Docker** – Containerization

## 🔄 Project Workflow

```text
Data Source
    ↓
MongoDB
    ↓
Data Ingestion
    ↓
Data Validation
    ↓
Data Transformation
    ↓
Model Training
    ↓
Model Evaluation
    ↓
Prediction
    ↓
FastAPI + HTML
    ↓
Docker Deployment
```

## 📌 Key Features

* Developed a **modular end-to-end ML pipeline** covering data ingestion, validation, transformation, model training, and prediction.
* Integrated **MongoDB** for storing and retrieving project data.
* Implemented **DVC** for data and model version control.
* Built a **FastAPI application with an HTML interface** for making predictions.
* Containerized the application using **Docker** for consistent deployment.

## 📂 Project Structure

```text
End-To-End-Vehicle-Insurance-Prediction/
│
├── .github/
├── config/
├── data_schema/
├── notebook/
├── src/
│   └── components/
│       ├── data_ingestion.py
│       ├── data_validation.py
│       ├── data_transformation.py
│       ├── model_trainer.py
│       └── model_evaluation.py
│
├── static/
├── templates/
├── app.py
├── Dockerfile
├── dvc.yaml
├── requirements.txt
├── setup.py
└── README.md
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Aksh-dev-code/End-To-End-Vehicle-Insurance-Prediction.git
cd End-To-End-Vehicle-Insurance-Prediction
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the FastAPI application

```bash
python app.py
```

The application can then be accessed through the local FastAPI server.

## 🐳 Docker

Build the Docker image:

```bash
docker build -t vehicle-insurance-prediction .
```

Run the container:

```bash
docker run -p 8000:8000 vehicle-insurance-prediction
```

## 📊 MLOps

This project demonstrates basic MLOps practices through:

* **DVC** → Data and model versioning
* **Modular programming** → Reusable ML components
* **Docker** → Reproducible application environment
* **FastAPI** → Model serving

## 👤 Author

**Anuska Maity**

GitHub: https://github.com/Aksh-dev-code
