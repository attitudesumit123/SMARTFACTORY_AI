import streamlit as st
import plotly.express as px

from modules.sensor_simulator import generate_sensor_data
from modules.failure_prediction import train_model

# Page Configuration
st.set_page_config(
    page_title="SmartFactory AI",
    page_icon="🏭",
    layout="wide"
)

# Main Title
st.title("🏭 SMARTFACTORY AI")

st.markdown("""
**Smart Manufacturing 4.0**

AI-Powered Digital Twin | Predictive Maintenance |
Real-Time Virtual Monitoring
""")

# Sidebar
st.sidebar.title("Factory Control Panel")
st.sidebar.success("System Online")

# Refresh Button
if st.button("🔄 Refresh Sensor Data"):
    st.rerun()

# Generate Sensor Data
data = generate_sensor_data()

# Train AI Model
model, accuracy = train_model()

# AI Failure Prediction
features = ["Temperature", "Vibration", "Pressure", "Power"]

data["Failure Risk (%)"] = (
    model.predict_proba(data[features])[:, 1] * 100
).round(2)

# AI Risk Status
def risk_status(risk):
    if risk >= 70:
        return "High Risk"
    elif risk >= 40:
        return "Medium Risk"
    else:
        return "Low Risk"

data["AI Status"] = data["Failure Risk (%)"].apply(risk_status)

# Dashboard Metrics
st.header("📊 Factory Overview")

total = len(data)
healthy = len(data[data["Status"] == "Normal"])
critical = len(data[data["Status"] == "Critical"])

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Machines", total)
col2.metric("Healthy Machines", healthy)
col3.metric("Critical Machines", critical)
col4.metric("AI Model Accuracy", f"{accuracy * 100:.2f}%")

st.divider()

# Machine Monitoring
st.header("📡 Virtual Machine Monitoring")

st.dataframe(data, use_container_width=True)

# Temperature Chart
st.subheader("🌡️ Temperature Monitoring")

fig1 = px.bar(
    data,
    x="Machine",
    y="Temperature",
    color="Status",
    title="Machine Temperature"
)

st.plotly_chart(fig1, use_container_width=True)

# Vibration Chart
st.subheader("⚙️ Vibration Monitoring")

fig2 = px.bar(
    data,
    x="Machine",
    y="Vibration",
    color="Status",
    title="Machine Vibration"
)

st.plotly_chart(fig2, use_container_width=True)

# Pressure Chart
st.subheader("💨 Pressure Monitoring")

fig3 = px.bar(
    data,
    x="Machine",
    y="Pressure",
    title="Machine Pressure"
)

st.plotly_chart(fig3, use_container_width=True)

# AI Failure Risk Analysis
st.header("🤖 AI Failure Prediction")

fig4 = px.bar(
    data,
    x="Machine",
    y="Failure Risk (%)",
    color="AI Status",
    title="Predicted Machine Failure Risk"
)

st.plotly_chart(fig4, use_container_width=True)

# Machine Health Status
st.subheader("🚨 AI Machine Health Status")

for index, row in data.iterrows():
    if row["AI Status"] == "High Risk":
        st.error(f'{row["Machine"]}: HIGH RISK')
    elif row["AI Status"] == "Medium Risk":
        st.warning(f'{row["Machine"]}: MEDIUM RISK')
    else:
        st.success(f'{row["Machine"]}: LOW RISK')

# Maintenance Recommendations
st.subheader("🛠️ AI Maintenance Recommendations")

for index, row in data.iterrows():
    if row["AI Status"] == "High Risk":
        st.error(
            f'{row["Machine"]}: Immediate inspection required!'
        )
    elif row["AI Status"] == "Medium Risk":
        st.warning(
            f'{row["Machine"]}: Schedule preventive maintenance.'
        )
    else:
        st.success(
            f'{row["Machine"]}: Machine operating normally.'
        )

# Footer
st.divider()

st.success("SMARTFACTORY AI Digital Twin System is Running!")

st.caption(
    "Industry 4.0 | AI-Based Predictive Maintenance | "
    "Simulated Sensor Data"
)