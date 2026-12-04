import streamlit as st
import pandas as pd
import joblib
import os

# Get the folder containing app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Locate the models folder
MODEL_DIR = os.path.join(BASE_DIR, "models", "models")

# Load saved model and feature names
# Check whether the model files exist
model_path = os.path.join(MODEL_DIR, "boston_housing_model.pkl")
features_path = os.path.join(MODEL_DIR, "feature_names.pkl")

st.write("App directory:", BASE_DIR)
st.write("Models directory:", MODEL_DIR)
st.write("Models folder exists:", os.path.exists(MODEL_DIR))

if os.path.exists(MODEL_DIR):
    st.write("Files inside models:", os.listdir(MODEL_DIR))

st.write("Model file exists:", os.path.isfile(model_path))
st.write("Feature file exists:", os.path.isfile(features_path))

# Load model files
model = joblib.load(model_path)
features = joblib.load(features_path)
# Page configuration
st.set_page_config(
    page_title="Boston Housing Predictor",
    page_icon="🏠",
    layout="wide"
)

# Application heading
st.title("🏠 Boston Housing Price Prediction")
st.write(
    "Enter property and neighbourhood information "
    "to estimate the median house value."
)

st.divider()

st.subheader("Property Information")

# Divide inputs into three columns
col1, col2, col3 = st.columns(3)

with col1:
    crim = st.number_input("Crime Rate (CRIM)", min_value=0.0, value=0.00632)
    zn = st.number_input("Residential Land (ZN)", min_value=0.0, value=18.0)
    indus = st.number_input("Industrial Land (INDUS)", min_value=0.0, value=2.31)
    chas = st.selectbox("Charles River (CHAS)", [0, 1])
    nox = st.number_input("Nitrogen Oxides (NOX)", min_value=0.0, value=0.538)

with col2:
    rm = st.number_input("Average Rooms (RM)", min_value=0.0, value=6.575)
    age = st.number_input("Older Housing (AGE)", min_value=0.0, value=65.2)
    dis = st.number_input("Distance (DIS)", min_value=0.0, value=4.09)
    rad = st.number_input("Highway Accessibility (RAD)", min_value=0, value=1)

with col3:
    tax = st.number_input("Property Tax (TAX)", min_value=0, value=296)
    ptratio = st.number_input("Pupil-Teacher Ratio", min_value=0.0, value=15.3)
    b = st.number_input("B Variable", min_value=0.0, value=396.9)
    lstat = st.number_input("Lower Status Population (LSTAT)", min_value=0.0, value=4.98)

st.divider()

# Prediction button
if st.button("Predict House Price", type="primary", use_container_width=True):
    user_data = {
        "crim": crim,
        "zn": zn,
        "indus": indus,
        "chas": chas,
        "nox": nox,
        "rm": rm,
        "age": age,
        "dis": dis,
        "rad": rad,
        "tax": tax,
        "ptratio": ptratio,
        "b": b,
        "lstat": lstat
    }

    # Prepare input
    input_df = pd.DataFrame([user_data])[features]

    # Make prediction
    prediction = model.predict(input_df)[0]

    # Display result
    st.success("Prediction completed successfully!")

    st.subheader("Estimated House Price")

    st.metric(
        label="Predicted Median House Value",
        value=f"${prediction * 1000:,.2f}"
    )

    st.info(
        "This is a machine learning estimate, "
        "not a professional property valuation."
    )

st.divider()

st.caption(
    "Boston Housing Price Prediction | "
    "Powered by Gradient Boosting Regression"
)
