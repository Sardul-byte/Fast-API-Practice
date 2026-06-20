# 🏥 Insurance Premium Category Predictor

An elegant, end-to-end Machine Learning web application that predicts a user's **Insurance Premium Category** (Low, Medium, or High) based on demographic, lifestyle, and health attributes.

The project features a **FastAPI backend API** to serve predictions and a **Streamlit frontend** with a premium, user-friendly interface. It offers a unique **Serverless fallback mode** that allows direct model inference within Streamlit for easy serverless deployment.

---

## 🚀 Key Features

* **Dual Deployment Modes**:
  * **Serverless (Local Model)**: Runs model inference directly inside the Streamlit container. **Highly recommended for effortless Streamlit Cloud deployment** since you don't need a separate running backend server!
  * **API Server (FastAPI)**: Routes prediction requests via HTTP POST to a running FastAPI backend.
* **Premium User Interface**: Includes a clean, responsive layout with visual feedback, confidence gauges, and detailed probability distribution charts.
* **Real-time Feature Engineering**: Automatically derives BMI, Lifestyle Risk, Age Group, and City Tier inputs on-the-fly.

---

## 📂 Project Directory Structure

```text
├── app.py                     # Main FastAPI application for ML predictions
├── frontend.py                # Premium Streamlit UI (Serverless / API mode)
├── requirements.txt           # Python dependency file (with version locking)
├── model.pkl                  # Trained Scikit-Learn RandomForest Pipeline (v1.6.1)
├── main.py                    # Patient records management CRUD API (secondary API)
├── patients.json              # Mock Database for patient management CRUD
├── insurance.csv              # Original dataset used for model training
└── fastapi_ml_model.ipynb     # Jupyter Notebook containing model training walkthrough
```

---

## 🔧 Installation & Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Sardul-byte/Fast-API-Practice.git
cd Fast-API-Practice
```

### 2. Create and Activate a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
> ⚠️ **Note**: `scikit-learn` is locked to version `1.6.1` to ensure compatibility with `model.pkl`. Using a different version of scikit-learn will result in an unpickling `AttributeError`.

---

## 🖥️ Running the Application Locally

You can run the Streamlit app by itself, or run both the Streamlit frontend and the FastAPI backend together.

### Option A: Running Streamlit in Serverless Mode (Recommended)
This runs the app without needing the FastAPI server running. Streamlit will load `model.pkl` and predict locally.
```bash
streamlit run frontend.py
```
1. Open the application in your browser (typically `http://localhost:8501`).
2. Make sure **"Serverless (Local Model)"** is selected under the *Prediction Mode* option in the sidebar.

---

### Option B: Running Both Backend & Frontend
1. **Start the FastAPI Backend Server**:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
   * The backend will run on `http://localhost:8000`.
   * You can test and inspect the API endpoints in the interactive Swagger docs at `http://localhost:8000/docs`.

2. **Start the Streamlit Frontend**:
   ```bash
   streamlit run frontend.py
   ```
3. In the Streamlit sidebar:
   * Select **"API Server (FastAPI)"** as the *Prediction Mode*.
   * Set the *API Endpoint URL* to `http://localhost:8000/predict`.

---

## ☁️ Deploying to Streamlit Community Cloud

Deploying is quick and completely free! 

1. Push your repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
3. Click **New App**, select your repo, branch, and set **Main file path** to `frontend.py`.
4. Click **Deploy!**
5. Once deployed, keep the sidebar setting as **Serverless (Local Model)**. The application will function independently, using the bundled `model.pkl` directly on Streamlit's servers without needing a separate hosted API.

---

## 🛠️ Summary of Fixes Applied

Here is a summary of the issues resolved to make the project deployable and fully functional:

1. **Created `requirements.txt`**: Added a requirements file containing all necessary packages (`streamlit`, `pandas`, `scikit-learn`, `requests`, `fastapi`, `pydantic`, `uvicorn`).
2. **Scikit-Learn Version Mismatch Fixed**: Configured `scikit-learn==1.6.1` in the requirements. The ML model was trained in 1.6.1; loading it with newer versions (e.g. `1.7.x`) resulted in an unpickling error (`AttributeError: Can't get attribute '_RemainderColsList'`).
3. **Aligned Payload Response Format**:
   - Updated `app.py`'s `/predict` endpoint to output confidence levels, class probabilities, and predicted categories inside a nested `"response"` JSON key.
   - This directly matches `frontend.py`'s parsing logic (`result["response"]`), resolving the "API Error" that occurred previously due to format mismatches.
4. **Enhanced Streamlit Interface**: 
   - Re-designed the layout into a clean, multi-column dashboard.
   - Added a **Serverless Mode** fallback to let the Streamlit app run independently without requiring a hosted API.
   - Added dynamic configuration of the API URL input directly inside the sidebar.
