# Hotel Customer Churn Prediction App

This project is a **Flask + Dash web application** that predicts whether a hotel guest will **cancel their booking (churn)**.  
It combines a **Flask REST API backend** with a **Dash frontend dashboard** for visualizations and user interaction.

---

## Features
- REST API endpoints:
  - `/api/predict` → Predict churn for given input
  - `/api/metrics` → Get model accuracy and evaluation metrics
  - `/api/health` → Health check
- Multi-page **Dash** app:
  - Dataset view
  - Categorical feature plots
  - Numerical feature plots
  - Prediction page (enter features → get churn prediction + probability)
- Pre-trained **scikit-learn pipeline** (`pipeline.cpkl`)
- Responsive UI with **Dash Bootstrap Components**
- Ready for **Docker + Gunicorn + Google Cloud Run** deployment

---

## Tech Stack
- **Backend**: Flask
- **Frontend**: Plotly Dash
- **Styling**: Dash Bootstrap Components
- **Machine Learning**: scikit-learn
- **Data Handling**: Pandas, NumPy

---

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/FizzBuzzK/ml_prediction_project.git
   cd hotel_prediction_project
2.	Create a virtual environment:
3.	python -m venv venv
4.	source venv/bin/activate   # Mac/Linux
5.	venv\Scripts\activate      # Windows
6.	Install dependencies:
7.	pip install -r requirements.txt


