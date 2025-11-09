import streamlit as st
import pandas as pd
import pickle
import altair as alt
import numpy as np

# Load trained model
MODEL_PATH = "insurace.pkl"
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="Insurance Cost Predictor", layout="centered")
st.title("🏥 Insurance Cost Prediction App")
st.write("Enter your details below to estimate your insurance cost.")

# Region encoding
region_map = {
    "southwest": 0,
    "southeast": 1,
    "northwest": 2,
    "northeast": 3
}

# Form layout
with st.form("insurance_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=0, max_value=120, value=25)
        sex = st.selectbox("Sex", ["male", "female"])
        bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)
    with col2:
        children = st.number_input("Number of Children", min_value=0, max_value=10, value=0)
        smoker = st.selectbox("Smoker", ["yes", "no"])
        region = st.selectbox("Region", list(region_map.keys()))
    submit = st.form_submit_button("🔮 Predict")

# Prediction and validation
if submit:
    if not (0 < age <= 120):
        st.warning("⚠️ Please enter a realistic age between 1 and 120.")
    elif not (10 <= bmi <= 60):
        st.warning("⚠️ Please enter a realistic BMI between 10 and 60.")
    else:
        # Encode input
        input_data = pd.DataFrame({
            "age": [age],
            "sex": [1 if sex == "male" else 0],
            "bmi": [bmi],
            "children": [children],
            "smoker": [1 if smoker == "yes" else 0],
            "region": [region_map[region]]
        })

        try:
            prediction = model.predict(input_data)[0]
            st.success(f"💰 Estimated Insurance Cost: ${prediction:,.2f}")

            # Save prediction & age to session state
            st.session_state['prediction'] = prediction
            st.session_state['age'] = age

        except Exception as e:
            st.error(f"Prediction failed: {e}")

# -----------------------------
# Show chart button
# -----------------------------
if 'prediction' in st.session_state:
    if st.button("📊 Show Prediction Chart"):
        prediction = st.session_state['prediction']
        age = st.session_state['age']

        # -----------------------------
        # Simulated dataset for avg cost (replace with your real dataset)
        # -----------------------------
        ages = np.arange(18, 66)
        # Example: random average cost
        np.random.seed(42)
        avg_cost = np.random.randint(4000, 20000, size=len(ages))
        avg_data = pd.DataFrame({"age": ages, "avg_cost": avg_cost})

        # Define good / average / bad zones dynamically from dataset percentiles
        good_threshold = np.percentile(avg_cost, 33)
        average_threshold = np.percentile(avg_cost, 66)
        max_cost = avg_cost.max() * 1.1  # some margin

        background = pd.DataFrame({
            "y_start": [0, good_threshold, average_threshold],
            "y_end": [good_threshold, average_threshold, max_cost],
            "color": ["green", "yellow", "red"]
        })

        rects = alt.Chart(background).mark_rect(opacity=0.3).encode(
            y='y_start:Q',
            y2='y_end:Q',
            color=alt.Color('color:N', scale=None)
        )

        # Average cost line
        line = alt.Chart(avg_data).mark_line(color='blue', size=3).encode(
            x='age',
            y='avg_cost'
        )

        # User predicted point
        pred_df = pd.DataFrame({"age": [age], "predicted_cost": [prediction]})
        point = alt.Chart(pred_df).mark_circle(color='black', size=200).encode(
            x='age',
            y='predicted_cost'
        )

        # Label on the point
        text = alt.Chart(pred_df).mark_text(
            align='left', baseline='middle', dx=7, dy=-7, color='black', fontSize=14
        ).encode(
            x='age',
            y='predicted_cost',
            text=alt.Text('predicted_cost:Q', format='$,.0f')
        )

        final_chart = rects + line + point + text

        st.altair_chart(final_chart.properties(
            title='💡 Your Predicted Insurance Cost vs Average by Age'
        ), use_container_width=True)
