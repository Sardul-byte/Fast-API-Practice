# 🏥 Insurance Premium Category Predictor

This is an end-to-end Machine Learning web application I built to predict a user's **Insurance Premium Category** (Low, Medium, or High) based on demographic, health, and lifestyle attributes.

🚀 **Live Streamlit App**: [Launch App](https://fast-api-practice-bm8asatmtltqpb9zaywzsq.streamlit.app/)

---

## 🛠️ How I Built This Project From Scratch

Here is the step-by-step process of how I designed, trained, and deployed this application.

### Phase 1: Data Exploration & Model Training
I started with a dataset containing insurance demographic details (`insurance.csv`).
1. **Jupyter Notebook Prototyping**: In `fastapi_ml_model.ipynb`, I loaded the data and performed exploratory analysis.
2. **Feature Engineering**:
   - Calculated **Body Mass Index (BMI)** using `weight / (height²)`
   - Derived **Lifestyle Risk** based on smoker status and BMI (categorized as Low, Medium, High).
   - Classified users into **Age Groups** (Young, Adult, Middle-aged, Senior).
   - Mapped cities to **City Tiers** (Tier 1, Tier 2, Tier 3).
3. **Pipeline Construction**:
   - Used scikit-learn's `ColumnTransformer` to one-hot encode categorical features (`age_group`, `lifestyle_risk`, `occupation`, `city_tier`) and pass numeric features (`bmi`, `income_lpa`) straight through.
   - Appended a `RandomForestClassifier` to compile the final pipeline.
4. **Serialization**: Exported the trained pipeline to `model.pkl` using python's `pickle`.

---

### Phase 2: FastAPI Backend Development
Next, I built a fast, production-grade REST API (`app.py`) to serve the model predictions.
1. **Input Validation**: Used `pydantic`'s `BaseModel` to create `UserInput` schema. This automatically validates incoming requests and computes feature variables (like BMI and lifestyle risk) dynamically using `@computed_field`.
2. **Predict Endpoint**: Created a POST `/predict` route that accepts incoming JSON payloads, converts them to a Pandas DataFrame, runs model inference, extracts class probabilities and confidence scores, and returns them in a structured JSON response.

---

### Phase 3: Streamlit Web UI Design
I built a premium, responsive web interface (`frontend.py`) using Streamlit to make model inference accessible.
1. **Interactive Form Layout**: Divided demographic inputs (Age, Height, Weight, Income, Smoker, City, Occupation) into user-friendly columns.
2. **Dual Prediction Modes**:
   - **Serverless (Local Model)**: Added this mode so the web app can run independently. It loads the `model.pkl` file and runs preprocessing/inference locally inside the Streamlit instance. This is perfect for single-platform cloud deployments!
   - **API Server**: Routes prediction requests via HTTP POST to the running FastAPI backend server.
3. **Visual Data Presentation**: Designed a custom glassmorphic layout card showing the predicted category and confidence percentage. Added a responsive bar chart to visualize class probabilities dynamically.

---

## 📂 Repository File Structure

* `app.py`: FastAPI server that loads `model.pkl` and handles POST requests.
* `frontend.py`: Streamlit frontend with support for both Serverless and API-connected runs.
* `requirements.txt`: Project dependencies with scikit-learn version pinned to ensure model compatibility.
* `model.pkl`: Serialized RandomForest pipeline classifier (v1.6.1).
* `fastapi_ml_model.ipynb`: Jupyter notebook walkthrough of the data analysis and training flow.
* `insurance.csv`: Raw demographic data.
* `main.py` / `patients.json`: Secondary Patient CRUD API management project files.

---

## 💻 Running the Project Locally

### 1. Install Dependencies
Initialize your virtual environment and install the requirements:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```
> ⚠️ **Note**: `scikit-learn` is locked to version `1.6.1` to match the model training environment and prevent unpickling issues.

### 2. Standalone Streamlit Run (Serverless)
To run the Streamlit app locally using the local model directly:
```bash
streamlit run frontend.py
```
*Make sure **"Serverless (Local Model)"** is selected in the sidebar!*

### 3. FastAPI and Streamlit Combined Run
To test the API-connected setup:
1. Start the FastAPI backend:
   ```bash
   uvicorn app:app --reload --port 8000
   ```
2. Start the Streamlit app:
   ```bash
   streamlit run frontend.py
   ```
3. Change the prediction mode in the sidebar to **API Server (FastAPI)** and point it to `http://localhost:8000/predict`.
