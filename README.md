# Kidney Disease Classification MLOps

![Python](https://img.shields.io/badge/Python-3.10-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.10.1-orange)
![MLflow](https://img.shields.io/badge/MLflow-Experiment%20Tracking-green)
![DVC](https://img.shields.io/badge/DVC-Pipeline-blueviolet)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)

## Overview

Kidney Disease Classification MLOps is an end to end Deep Learning and MLOps project that classifies kidney CT scan images into two categories:

* Normal
* Tumor

The project demonstrates the complete machine learning lifecycle, including data ingestion, model training, experiment tracking, pipeline orchestration, web application deployment, and containerization.

The model is built using VGG16 Transfer Learning with TensorFlow and follows MLOps best practices using MLflow, DVC, Flask, Docker, and Git.

---

## Project Highlights

* VGG16 Transfer Learning for kidney CT scan classification
* 82.80% validation accuracy
* MLflow experiment tracking and model registry
* DVC pipeline orchestration
* Flask based prediction web application
* Docker containerization for deployment

---

## Project Architecture

```text
Dataset
   │
   ▼
Data Ingestion
   │
   ▼
Prepare Base Model
   │
   ▼
VGG16 Transfer Learning
   │
   ▼
Model Training
   │
   ▼
Model Evaluation
   │
   ▼
MLflow Experiment Tracking
   │
   ▼
Prediction Pipeline
   │
   ▼
Flask Web Application
   │
   ▼
Docker Container
```

---

## Application Demo

### Home Page

![Home Page](assets/homepage.png)

### Normal Prediction

![Normal Prediction](assets/normal_prediction.png)

### Tumor Prediction

![Tumor Prediction](assets/tumor_prediction.png)

---

## DVC Pipeline DAG

The complete training workflow is orchestrated using DVC.

![DVC Pipeline](assets/dvc_pipeline.png)

Pipeline Stages:

1. Data Ingestion
2. Prepare Base Model
3. Model Training
4. Model Evaluation

Generate the pipeline DAG:

```bash
dvc dag
```

Run the full DVC pipeline:

```bash
dvc repro
```

---

## Features

* Binary classification of kidney CT scan images
* VGG16 Transfer Learning
* Modular project structure
* YAML based configuration management
* DVC pipeline orchestration
* MLflow experiment tracking and model registry
* Flask based web interface
* Docker containerization
* GitHub ready project structure

---

## Technology Stack

### Machine Learning

* TensorFlow 2.10.1
* NumPy
* Pandas

### MLOps

* MLflow
* DVC
* Git
* GitHub

### Deployment

* Flask
* Docker

### Utilities

* Python
* YAML
* Jupyter Notebook

---

## Dataset

The dataset contains kidney CT scan images categorized into two classes:

```text
Kidney CT Scan Dataset
│
├── Normal
└── Tumor
```

### Dataset Statistics

| Class  | Images |
| ------ | ------ |
| Normal | 240    |
| Tumor  | 225    |
| Total  | 465    |

---

## Project Structure

```text
Kidney-Disease-Classification-MLOps
│
├── artifacts
├── assets
├── config
├── logs
├── research
│
├── src
│   └── kidneyClassifier
│       ├── components
│       ├── config
│       ├── constants
│       ├── entity
│       ├── pipeline
│       └── utils
│
├── static
│   └── uploads
│
├── templates
├── .github
│
├── app.py
├── main.py
├── dvc.yaml
├── params.yaml
├── Dockerfile
├── requirements.txt
├── setup.py
└── README.md
```

---

## MLflow Experiment Tracking

MLflow is used to track experiments, log parameters, monitor evaluation metrics, store model artifacts, and register trained models.

### MLflow Dashboard

![MLflow Dashboard](assets/mlflow_dashboard.png)

### Logged Metrics

| Metric   | Value  |
| -------- | ------ |
| Accuracy | 82.80% |
| Loss     | 0.3377 |

### Registered Model

```text
VGG16KidneyModel
```

Model Version:

```text
v1
```

Run MLflow UI:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns
```

Open:

```text
http://localhost:5000
```

---

## Model Performance

| Metric              | Score  |
| ------------------- | ------ |
| Validation Accuracy | 82.80% |
| Loss                | 0.3377 |

The model achieved 82.80% validation accuracy on unseen kidney CT scan images using VGG16 Transfer Learning and was successfully tracked and registered using MLflow.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Mashrur-Shakhawat-Sayan/Kidney-Disease-Classification-MLOps.git
```

```bash
cd Kidney-Disease-Classification-MLOps
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Training Pipeline

Run the complete pipeline:

```bash
dvc repro
```

Run a specific stage:

```bash
dvc repro -f evaluation
```

Check pipeline graph:

```bash
dvc dag
```

---

## Run Application

```bash
python app.py
```

Application URL:

```text
http://localhost:8080
```

---

## Docker

Build Docker Image:

```bash
docker build -t kidney-classifier .
```

Run Container:

```bash
docker run -p 8080:8080 kidney-classifier
```

Application URL:

```text
http://localhost:8080
```

---

## Prediction Workflow

1. Upload Kidney CT Scan Image
2. Preprocess the uploaded image
3. Pass the image through the trained VGG16 model
4. Generate the prediction
5. Calculate confidence score
6. Display the final result in the web application

### Example Output

```text
Prediction: Tumor
Confidence: 95.99%
```

---

## Key Learnings

* Transfer Learning with VGG16
* Deep Learning model training
* Experiment tracking using MLflow
* Model registration using MLflow Model Registry
* Data versioning using DVC
* Pipeline orchestration
* Flask based model deployment
* Docker containerization
* End to end MLOps workflow

---

## Future Improvements

* Multi class kidney disease classification
* Advanced CNN architectures
* Model monitoring
* CI/CD automation
* Cloud deployment
* Explainable AI integration
* Grad CAM visualization

---

## Author

Mashrur Shakhawat Sayan

GitHub:

https://github.com/Mashrur-Shakhawat-Sayan

---

## License

This project is intended for educational and research purposes.
