# 🏥 Health & Insurance Analytics Platform

An end-to-end Python web application platform containing two production-grade microservices:
1. **Insurance Premium Category Predictor**: A Machine Learning web application (FastAPI + Streamlit + RandomForest) predicting insurance premium categories (Low, Medium, High).
2. **Patient Management System**: A lightweight REST API service (FastAPI + local JSON-based storage) managing patient records with auto-calculated health metrics (BMI, Health Verdict) and dynamic sorting.

🚀 **Live Streamlit App**: [Launch Premium Predictor App](https://fast-api-practice-bm8asatmtltqpb9zaywzsq.streamlit.app/)

---

## 🛠️ Tech Stack & Key Features

* **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/) (high performance, automatic Swagger/OpenAPI docs, Pydantic data validation).
* **Machine Learning**: [scikit-learn](https://scikit-learn.org/) (RandomForestClassifier, ColumnTransformer pipeline).
* **Web UI**: [Streamlit](https://streamlit.io/) (responsive layout, dual-mode backend selector, probability visualization charts).
* **Storage / Serialization**: Serialization via `pickle`, and persistent client records in a structured JSON database (`patients.json`).

---

## 📂 Repository File Structure

* 📂 **`fastapi-demo-api-main`**
  * 📄 `app.py`: FastAPI backend for the Insurance Premium Predictor.
  * 📄 `frontend.py`: Streamlit frontend supporting local (Serverless) and remote (API Server) inference.
  * 📄 `main.py`: FastAPI server for the Patient Management System.
  * 📄 `patients.json`: Local JSON database representing the storage for the Patient Management System.
  * 📄 `model.pkl`: Serialized scikit-learn RandomForest classifier pipeline (v1.6.1).
  * 📄 `fastapi_ml_model.ipynb`: Jupyter notebook documenting the data exploration, feature engineering, and model training workflow.
  * 📄 `insurance.csv`: Demographics, health, and lifestyle attributes training dataset.
  * 📄 `requirements.txt`: Python package dependencies pinned for environment compatibility.

---

## 💻 Setup & Installation

### 1. Initialize Virtual Environment
Clone the repository and set up a virtual environment:
```bash
# Create environment
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

### 2. Install Project Dependencies
```bash
pip install -r requirements.txt
```
> [!IMPORTANT]  
> The version of `scikit-learn` is locked to `1.6.1` to match the model training environment and prevent unpickling / compatibility issues.

---

## 🏥 Microservice 1: Insurance Premium Predictor

This service predicts whether a user falls into a **Low**, **Medium**, or **High** insurance premium category based on demographic and lifestyle indicators.

### Data Engineering & Pipeline
1. **Feature Construction**:
   - **Body Mass Index (BMI)**: `weight / (height²)`
   - **Lifestyle Risk**: Evaluated as `High` (smoker & BMI > 30), `Medium` (smoker or BMI > 27), and `Low` (otherwise).
   - **Age Groups**: Categorized as `Young` (<25), `Adult` (<45), `Middle-aged` (<60), and `Senior` (≥60).
   - **City Tiers**: Mapped dynamically based on list inclusion (Tier 1, Tier 2, Tier 3).
2. **ML Pipeline**: A compiled `ColumnTransformer` (one-hot encoding categorical attributes, scaling/passing numerical attributes) piped into a `RandomForestClassifier`.

### Running the Predictor App

#### Mode A: Standalone Web Interface (Serverless)
Run the Streamlit application independently by loading the model locally inside the Streamlit instance:
```bash
streamlit run frontend.py
```
*Select **"Serverless (Local Model)"** in the sidebar settings.*

#### Mode B: API-Connected Setup
1. Start the FastAPI prediction backend:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
2. Start the Streamlit application:
   ```bash
   streamlit run frontend.py
   ```
3. Change the prediction mode in the sidebar to **API Server (FastAPI)** and set the endpoint URL to `http://localhost:8000/predict`.

### API Documentation: `/predict`
* **Method**: `POST`
* **Content-Type**: `application/json`
* **Request Schema (`UserInput`)**:
  ```json
  {
    "age": 30,
    "weight": 70.0,
    "height": 1.75,
    "income_lpa": 8.5,
    "smoker": false,
    "city": "Mumbai",
    "occupation": "private_job"
  }
  ```
* **Response Payload**:
  ```json
  {
    "response": {
      "predicted_category": "Medium",
      "confidence": 0.85,
      "class_probabilities": {
        "Low": 0.10,
        "Medium": 0.85,
        "High": 0.05
      }
    }
  }
  ```

---

## 📋 Microservice 2: Patient Management System

A lightweight, robust REST API for managing patient health profiles. It auto-calculates BMI, assigns a health classification verdict, and supports complex querying such as sorting.

### API Endpoint Reference

| Method | Endpoint | Query / Path Parameters | Description |
| :--- | :--- | :--- | :--- |
| **GET** | `/` | None | Welcome message |
| **GET** | `/about` | None | Service description |
| **GET** | `/view` | None | Fetch all patient records in the database |
| **GET** | `/patient/{patient_id}` | `patient_id` (Path) | Retrieve details of a specific patient |
| **GET** | `/sort` | `sort_by` (height, weight, or bmi), `order` (asc or desc) | Retrieve all patients sorted by selected field |
| **POST** | `/create` | JSON Body (`Patient`) | Create a new patient record (auto-calculates BMI/Verdict) |
| **PUT** | `/edit/{patient_id}` | `patient_id` (Path), JSON Body (`PatientUpdate`) | Modify details of an existing patient (auto-recalculates) |
| **DELETE** | `/delete/{patient_id}` | `patient_id` (Path) | Delete a patient from the database |

### Running the Patient Manager
Start the Uvicorn server pointing to `main.py`:
```bash
uvicorn main:app --reload --port 5000
```
Access the interactive Swagger API documentation at: `http://localhost:5000/docs`

---

## 🧪 Testing the APIs (Examples)

### 1. Test Premium Predictor API
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d "{\"age\": 45, \"weight\": 95.0, \"height\": 1.8, \"income_lpa\": 12.0, \"smoker\": true, \"city\": \"Pune\", \"occupation\": \"business_owner\"}"
```

### 2. Create a Patient
```bash
curl -X POST "http://localhost:5000/create" \
     -H "Content-Type: application/json" \
     -d "{\"id\": \"P006\", \"name\": \"Siddharth Sharma\", \"city\": \"Delhi\", \"age\": 34, \"gender\": \"male\", \"height\": 1.8, \"weight\": 82.0}"
```

### 3. Sort Patients by BMI (Descending)
```bash
curl "http://localhost:5000/sort?sort_by=bmi&order=desc"
```
