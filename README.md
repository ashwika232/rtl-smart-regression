# AI-Assisted Smart Regression Framework for RTL Verification

## Overview
This project uses Machine Learning to improve RTL verification regression analysis.

The system helps verification engineers:
- Predict high-risk test failures
- Find similar failed runs
- Generate smart regression plans under time constraints

The project combines:
- Synthetic verification datasets
- Machine Learning models
- FastAPI backend
- Frontend dashboard

---

## Features

### Risk Prediction
Predicts probability of test failure using Machine Learning.

### Similar Failure Detection
Uses TF-IDF and Cosine Similarity to find top 3 similar failed runs.

### Smart Regression Planner
Selects the best tests within a given runtime budget.

### Dashboard
Displays:
- PASS/FAIL status
- Risk scores
- Similar failures
- Regression plans

---

## Tech Stack

### Backend
- Python
- FastAPI

### Machine Learning
- Scikit-learn
- Random Forest
- TF-IDF Vectorization
- Cosine Similarity

### Frontend
- HTML
- CSS
- JavaScript

### Dataset
Synthetic RTL verification dataset

---

## Project Structure

```bash
rtl-smart-regression/

backend/
frontend/
models/
dataset/

verification_history.csv
requirements.txt
README.md
```

---

## API Endpoints

### Dashboard
```bash
GET /dashboard
```

### Similar Failures
```bash
GET /similar/{run_id}
```

### Smart Regression Planner
```bash
GET /smart_plan?budget=20
```

---

## Installation

### Clone Repository

```bash
git clone <your-repository-link>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
cd backend
uvicorn main:app --reload
```

---

## Future Improvements

- Integration with real RTL simulator logs
- Cloud deployment using AWS
- Advanced Deep Learning models
- Better regression optimization

---

## Authors

- Ashwika
