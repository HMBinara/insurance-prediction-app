import streamlit as st
import pandas as pd
import pickle
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import os
import warnings
from sklearn.exceptions import InconsistentVersionWarning

warnings.filterwarnings("ignore", category=InconsistentVersionWarning)

# Page configuration
st.set_page_config(page_title="Insurance Predictor Pro", layout="wide", page_icon="🏥")

# --- CUSTOM CSS ---
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css("style.css")

# --- MODEL LOADING ---
MODEL_PATH = "insurance.pkl"

@st.cache_resource # Model eka hama welema load wenna ona nathi wenna cache karanawa
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None, f"File '{MODEL_PATH}' not found."
    try:
        with open(MODEL_PATH, "rb") as file:
            return pickle.load(file), None
    except Exception as e:
        return None, str(e)

model, error_msg = load_model()

# --- SIDEBAR INPUTS ---
st.sidebar.header("📊 User Information")
st.sidebar.markdown("Adjust your details to see real-time prediction.")

region_map = {"southwest": 0, "southeast": 1, "northwest": 2, "northeast": 3}

with st.sidebar:
    age = st.slider("Age", 18, 100, 25)
    sex = st.radio("Sex", ["male", "female"], horizontal=True)
    bmi = st.slider("BMI", 10.0, 60.0, 25.0, step=0.1)
    children = st.number_input("Children", 0, 10, 0)
    smoker = st.selectbox("Smoker", ["no", "yes"])
    region = st.selectbox("Region", list(region_map.keys()))
    
    st.markdown("---")
    st.info("Developed by [HMBinara](https://github.com/HMBinara)")

# --- MAIN PAGE ---
st.title("🏥 Insurance Cost Prediction Dashboard")
st.markdown("Enter your details in the sidebar to get an instant insurance premium estimate.")

if model is None:
    st.error(f"⚠️ Failed to load model: {error_msg}")
else:
    # Prepare Data
    input_data = pd.DataFrame({
        "age": [age],
        "sex": [1 if sex == "male" else 0],
        "bmi": [bmi],
        "children": [children],
        "smoker": [1 if smoker == "yes" else 0],
        "region": [region_map[region]]
    })

    # Prediction
    prediction = model.predict(input_data)[0]

    # Calculate BMI Status
    if bmi < 18.5:
        bmi_status = "Underweight"
    elif 18.5 <= bmi < 25:
        bmi_status = "Normal"
    elif 25 <= bmi < 30:
        bmi_status = "Overweight"
    else:
        bmi_status = "Obese"

    # --- TOP METRICS ---
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Estimated Annual Cost", f"${prediction:,.2f}")
    with col2:
        st.metric("BMI Status", bmi_status)
    with col3:
        st.metric("Smoker Surcharge", "Yes" if smoker == "yes" else "No")

    st.markdown("---")

    # --- PLOTLY VISUALIZATIONS ---
    left_chart, right_chart = st.columns([1, 1])

    with left_chart:
        st.subheader("Cost Index Gauge")
        # Plotly Gauge Chart
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = prediction,
            domain = {'x': [0, 1], 'y': [0, 1]},
            gauge = {
                'axis': {'range': [None, 50000], 'tickwidth': 1},
                'bar': {'color': "#2E86C1"},
                'steps': [
                    {'range': [0, 10000], 'color': "#D5F5E3"},
                    {'range': [10000, 30000], 'color': "#FCF3CF"},
                    {'range': [30000, 50000], 'color': "#FADBD8"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': prediction
                }
            }
        ))
        fig_gauge.update_layout(height=350, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_gauge, width="stretch")

    with right_chart:
        st.subheader("Your Position vs Average")
        # Simulated Comparison Chart
        avg_ages = np.array([18, 25, 35, 45, 55, 65])
        avg_costs = np.array([5000, 8000, 12000, 18000, 25000, 32000])
        
        fig_trend = px.line(x=avg_ages, y=avg_costs, labels={'x':'Age', 'y':'Avg Cost'}, markers=True)
        fig_trend.add_scatter(x=[age], y=[prediction], mode='markers', 
                             marker=dict(size=15, color='red'), name='You')
        
        fig_trend.update_layout(height=350)
        st.plotly_chart(fig_trend, width="stretch")

    st.success(f"Based on your profile, your estimated annual premium is **${prediction:,.2f}**.")