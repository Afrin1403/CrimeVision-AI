import streamlit as st

st.set_page_config(
    page_title="CrimeVision AI",
    page_icon="🚔",
    layout="wide"
)

st.title("🚔 CrimeVision AI")

st.subheader(
    "Crime Intelligence & Risk Analysis Dashboard"
)

st.write(
    "Analyze crime hotspots, risk scores, and crime patterns."
)
st.sidebar.title("CrimeVision Controls")

district = st.sidebar.selectbox(
    "Select District",
    [8, 11, 7, 6, 4]
)

hour = st.sidebar.slider(
    "Select Hour",
    0,
    23,
    12
)
st.write("### Selected Inputs")

st.write(f"District: {district}")

st.write(f"Hour: {hour}")
risk_score = 0

if district in [8, 11]:
    risk_score += 50

if hour >= 18 and hour <= 22:
    risk_score += 50

if risk_score >= 80:
    risk_level = "HIGH 🔴"

elif risk_score >= 40:
    risk_level = "MEDIUM 🟠"

else:
    risk_level = "LOW 🟢"

st.write("## Risk Assessment")

st.metric(
    "Risk Level",
    risk_level
)
import pandas as pd

danger_data = pd.DataFrame({
    "District":[11,8,11,11,8],
    "Hour":[19,0,20,12,12],
    "Crime_Count":[32096,31879,30122,29907,29758]
})
st.write("## Top Dangerous Locations")

st.dataframe(danger_data)
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        "7.8M"
    )

with col2:
    st.metric(
        "High Risk District",
        "11"
    )

with col3:
    st.metric(
        "Peak Crime Hour",
        "19"
    )
import pandas as pd

trend_data = pd.DataFrame({
    "Year":[2019,2020,2021,2022,2023],
    "Crime_Count":[262000,212000,208000,239000,131000]
})

st.write("## Crime Trend Over Years")

st.line_chart(
    trend_data.set_index("Year")
)
csv = danger_data.to_csv(index=False)

st.download_button(
    label="📥 Download Risk Report",
    data=csv,
    file_name="crime_risk_report.csv",
    mime="text/csv"
)
        