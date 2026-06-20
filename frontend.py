import streamlit as st
import requests
import pickle
import pandas as pd
import os

# Set page config for a premium look
st.set_page_config(
    page_title="Insurance Premium Predictor",
    page_icon="🏥",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom styling for a modern, glassmorphic UI
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(45deg, #2196F3, #00BCD4);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #1E88E5, #00ACC1);
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.15);
        transform: translateY(-2px);
    }
    .result-card {
        padding: 1.5rem;
        border-radius: 12px;
        background-color: white;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-top: 1.5rem;
    }
    .category-high {
        color: #e53935;
        font-weight: bold;
        font-size: 1.5rem;
    }
    .category-medium {
        color: #ffb300;
        font-weight: bold;
        font-size: 1.5rem;
    }
    .category-low {
        color: #43a047;
        font-weight: bold;
        font-size: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# City tiers definitions for preprocessing
tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]

# Helper function to perform local/serverless inference
def predict_locally(age, weight, height, income_lpa, smoker, city, occupation):
    bmi = weight / (height ** 2)
    
    # Calculate lifestyle risk
    if smoker and bmi > 30:
        lifestyle_risk = "high"
    elif smoker or bmi > 27:
        lifestyle_risk = "medium"
    else:
        lifestyle_risk = "low"
        
    # Calculate age group
    if age < 25:
        age_group = "young"
    elif age < 45:
        age_group = "adult"
    elif age < 60:
        age_group = "middle_aged"
    else:
        age_group = "senior"
        
    # Calculate city tier
    if city in tier_1_cities:
        city_tier = 1
    elif city in tier_2_cities:
        city_tier = 2
    else:
        city_tier = 3
        
    # Check if model pickle exists
    model_path = 'model.pkl'
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file '{model_path}' not found. Place it in the directory to run serverless predictions.")
        
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
        
    input_df = pd.DataFrame([{
        'bmi': bmi,
        'age_group': age_group,
        'lifestyle_risk': lifestyle_risk,
        'city_tier': city_tier,
        'income_lpa': income_lpa,
        'occupation': occupation
    }])
    
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)[0]
    classes = model.classes_
    class_probabilities = {str(c): float(p) for c, p in zip(classes, probabilities)}
    confidence = float(max(probabilities))
    
    return {
        'predicted_category': prediction,
        'confidence': confidence,
        'class_probabilities': class_probabilities
    }

# Sidebar configuration
st.sidebar.image("https://img.icons8.com/clouds/100/hospital.png", width=80)
st.sidebar.header("Deployment Settings")
mode = st.sidebar.radio(
    "Prediction Mode",
    ["Serverless (Local Model)", "API Server (FastAPI)"],
    help="Serverless runs inference directly in Streamlit. API Server routes requests to a FastAPI instance."
)

api_url = "http://localhost:8000/predict"
if mode == "API Server (FastAPI)":
    api_url = st.sidebar.text_input(
        "API Endpoint URL",
        value="http://localhost:8000/predict",
        help="Provide the full URL of your hosted FastAPI '/predict' endpoint (e.g. http://34.226.152.222:8000/predict)"
    )

# Main UI layout
st.markdown("<h1 style='text-align: center;'>🏥 Insurance Premium Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>Enter user details below to predict their insurance premium category using Machine Learning.</p>", unsafe_allow_html=True)
st.divider()

# Input layout using columns for compact, premium feel
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=119, value=30, step=1, help="Age of the user")
    weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0, step=0.1, help="Weight of the user in kilograms")
    height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.70, step=0.01, help="Height of the user in meters")

with col2:
    income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0, step=0.5, help="Annual income in Lakhs Per Annum")
    smoker = st.selectbox("Smoker status", options=[True, False], format_func=lambda x: "Yes" if x else "No", help="Does the user smoke?")
    city = st.text_input("City", value="Mumbai", help="The city where the user lives")

occupation = st.selectbox(
    "Occupation",
    options=['private_job', 'government_job', 'business_owner', 'freelancer', 'student', 'retired', 'unemployed'],
    help="Primary occupation of the user"
)

st.write("") # Spacer

if st.button("Predict Premium Category"):
    prediction_results = None
    
    if mode == "Serverless (Local Model)":
        with st.spinner("Loading model and predicting locally..."):
            try:
                prediction_results = predict_locally(age, weight, height, income_lpa, smoker, city, occupation)
            except Exception as e:
                st.error(f"❌ Serverless Inference Error: {e}")
    else:
        # API prediction mode
        input_data = {
            "age": int(age),
            "weight": float(weight),
            "height": float(height),
            "income_lpa": float(income_lpa),
            "smoker": bool(smoker),
            "city": city,
            "occupation": occupation
        }
        with st.spinner("Sending request to FastAPI backend..."):
            try:
                response = requests.post(api_url, json=input_data)
                if response.status_code == 200:
                    result = response.json()
                    if "response" in result:
                        prediction_results = result["response"]
                    else:
                        prediction_results = result  # Fallback in case of raw response
                else:
                    st.error(f"❌ API Error: Received HTTP status code {response.status_code}")
                    st.json(response.json() if response.content else {})
            except requests.exceptions.ConnectionError:
                st.error(f"❌ Connection Error: Could not connect to API server at {api_url}. Check if the server is running or switch to 'Serverless' mode.")

    # Render prediction results
    if prediction_results:
        # Normalize response keys to lowercase for safety
        normalized_results = {k.lower(): v for k, v in prediction_results.items()}
        
        pred_cat = normalized_results.get("predicted_category", "Unknown")
        confidence = normalized_results.get("confidence", 0.0)
        probs = normalized_results.get("class_probabilities", {})

        st.success("🎉 Prediction completed successfully!")
        
        # Display results in a stylish card
        st.markdown(f"""
            <div class="result-card">
                <h3>Prediction Results ({mode.split()[0]})</h3>
                <hr style="margin: 0.5rem 0 1.5rem 0; border: 0.5px solid #eee;">
                <p style="font-size: 1.1rem; margin-bottom: 0.2rem;">Predicted Insurance Premium Category:</p>
                <span class="category-{pred_cat.lower()}">{pred_cat}</span>
                <p style="font-size: 1.1rem; margin-top: 1.5rem; margin-bottom: 0.2rem;">Confidence Score:</p>
                <b style="font-size: 1.3rem; color: #1E88E5;">{confidence * 100:.1f}%</b>
            </div>
        """, unsafe_allow_html=True)
        
        # Display progress bar for confidence
        st.progress(float(confidence))

        # Show probabilities chart
        st.write("")
        st.write("📊 **Class Probabilities:**")
        
        # Format probabilities for a nice bar chart
        chart_data = pd.DataFrame({
            "Probability": [p * 100 for p in probs.values()]
        }, index=probs.keys())
        st.bar_chart(chart_data)
