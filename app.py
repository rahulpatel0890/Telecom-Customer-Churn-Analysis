import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import plotly.express as px


# -----------------------------
# Load trained pipeline
# -----------------------------
model = joblib.load("model/churn_pipeline.pkl")

BUSINESS_THRESHOLD = 0.20

# -----------------------------
# App Title
# -----------------------------
st.title("📉 Customer Churn Prediction App")
st.markdown("Predict churn probability and risk segment")

# -----------------------------
# User Inputs
# -----------------------------
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=18, max_value=100, value=35)

country = st.selectbox("Country", ["India", "UAE"])
city = st.text_input("City", "Mumbai")
region = st.text_input("Region", "West")

tenure_months = st.number_input("Tenure (months)", min_value=0, value=12)

contract_type = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year", "Two year"]
)

payment_method = st.selectbox(
    "Payment Method",
    ["Credit Card", "Debit Card", "UPI", "Net Banking"]
)

internet_service = st.selectbox(
    "Internet Service",
    ["Fiber", "DSL", "None"]
)

avg_monthly_usage_gb = st.number_input(
    "Avg Monthly Usage (GB)", min_value=0.0, value=100.0
)

international_calls = st.selectbox(
    "International Calls",
    ["No", "Yes"]
)

support_calls_last_3m = st.number_input(
    "Support Calls (Last 3 Months)", min_value=0, value=1
)

downtime_hours_last_3m = st.number_input(
    "Downtime Hours (Last 3 Months)", min_value=0.0, value=2.0
)

monthly_charges = st.number_input(
    "Monthly Charges", min_value=0.0, value=1000.0
)

total_charges = st.number_input(
    "Total Charges", min_value=0.0, value=12000.0
)

late_payments_last_6m = st.number_input(
    "Late Payments (Last 6 Months)", min_value=0, value=0
)

discount_applied = st.selectbox(
    "Discount Applied",
    ["No", "Yes"]
)

avg_bill_increase_pct = st.number_input(
    "Avg Bill Increase (%)", min_value=0.0, value=5.0
)

# -----------------------------
# Convert to model-ready format
# -----------------------------
input_data = pd.DataFrame([{
    "gender": gender,
    "age": int(age),
    "country": country,
    "city": city,
    "region": region,
    "tenure_months": int(tenure_months),
    "contract_type": contract_type,
    "payment_method": payment_method,
    "internet_service": internet_service,
    "avg_monthly_usage_gb": float(avg_monthly_usage_gb),
    "international_calls": 1 if international_calls == "Yes" else 0,
    "support_calls_last_3m": int(support_calls_last_3m),
    "downtime_hours_last_3m": float(downtime_hours_last_3m),
    "monthly_charges": float(monthly_charges),
    "total_charges": float(total_charges),
    "late_payments_last_6m": int(late_payments_last_6m),
    "discount_applied": 1 if discount_applied == "Yes" else 0,
    "avg_bill_increase_pct": float(avg_bill_increase_pct)
}])

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔍 Predict Churn"):
    prob = model.predict_proba(input_data)[0][1]

    if prob >= 0.5:
        risk_label = "High Risk"
        risk_color = "red"
    elif prob >= BUSINESS_THRESHOLD:
        risk_label = "Medium Risk"
        risk_color = "orange"
    else:
        risk_label = "Low Risk"
        risk_color = "green"

    st.subheader("📊 Prediction Result")

    # KPI-style display
    col1, col2 = st.columns(2)
    col1.metric("Churn Probability", f"{prob:.2%}")
    col2.markdown(
        f"<h3 style='color:{risk_color};'>Risk Level: {risk_label}</h3>",
        unsafe_allow_html=True
    )

    st.divider()

    # -----------------------------
    # Probability Bar Chart
    # -----------------------------
    prob_df = pd.DataFrame({
        "Category": ["Will Churn", "Will Not Churn"],
        "Probability": [prob, 1 - prob]
    })

    fig = px.bar(
        prob_df,
        x="Category",
        y="Probability",
        color="Category",
        text_auto=".2%",
        title="Churn Probability Distribution",
        color_discrete_sequence=["#ff4d4d", "#2ecc71"]
    )

    fig.update_layout(yaxis_tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

    # -----------------------------
    # Risk Donut Chart
    # -----------------------------
    risk_df = pd.DataFrame({
        "Risk Segment": ["Low Risk", "Medium Risk", "High Risk"],
        "Score": [
            max(0, BUSINESS_THRESHOLD - prob),
            abs(prob - BUSINESS_THRESHOLD),
            prob
        ]
    })

    donut = px.pie(
        risk_df,
        names="Risk Segment",
        values="Score",
        hole=0.5,
        title="Customer Risk Profile",
        color="Risk Segment",
        color_discrete_map={
            "Low Risk": "green",
            "Medium Risk": "orange",
            "High Risk": "red"
        }
    )

    st.plotly_chart(donut, use_container_width=True)