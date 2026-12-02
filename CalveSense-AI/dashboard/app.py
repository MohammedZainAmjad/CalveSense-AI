import streamlit as st
import pandas as pd
from datetime import date, timedelta
import plotly.express as px

st.set_page_config(page_title="CalveSense | Livestock Monitor", page_icon="🐄", layout="wide")
st.title("🐄 CalveSense")
st.caption("AI-assisted smart calving detection and livestock monitoring | Prototype dashboard")
st.warning("DEMO INTERFACE — illustrative records only. No live sensor or validated prediction model is connected.")

with st.sidebar:
    st.header("Farm profile")
    st.text_input("Farm name", "Mysuru Pilot Farm")
    cow_id = st.selectbox("Select cow", ["COW-001", "COW-002", "COW-003"])
    st.date_input("Expected calving date", date.today() + timedelta(days=12))
    st.caption("Use real records only with farmer consent.")

c1,c2,c3,c4 = st.columns(4)
c1.metric("Registered cows","03",help="Illustrative demo value")
c2.metric("Device status","Demo",help="No wearable connected")
c3.metric("Active alerts","0",help="No live alert engine")
c4.metric("Battery","—",help="Hardware integration pending")

st.subheader(f"Animal overview: {cow_id}")
left,right = st.columns([1.3,1])
with left:
    demo = pd.DataFrame({
        "Time":pd.date_range(end=pd.Timestamp.now(),periods=24,freq="h"),
        "Movement index (illustrative)":[18,20,17,19,22,21,18,17,20,23,21,19,18,20,22,24,20,19,18,21,23,20,19,18]
    })
    fig=px.line(demo,x="Time",y="Movement index (illustrative)",title="Illustrative movement trend — not real sensor data")
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.markdown("#### Monitoring summary")
    st.info("No live device connected.")
    st.markdown("- Sensor: MPU6050 (planned)\n- Controller: ESP32 (planned)\n- Detection model: under development\n- SMS integration: planned")

st.subheader("Alert centre")
st.dataframe(pd.DataFrame([{"Timestamp":"—","Cow ID":"—","Alert":"No live alerts","Status":"Demo"}]),use_container_width=True,hide_index=True)
st.subheader("Farm records")
st.dataframe(pd.DataFrame([
    {"Cow ID":"COW-001","Pregnancy record":"Demo only","Expected calving":"Not entered","Last observation":"Not connected"},
    {"Cow ID":"COW-002","Pregnancy record":"Demo only","Expected calving":"Not entered","Last observation":"Not connected"},
    {"Cow ID":"COW-003","Pregnancy record":"Demo only","Expected calving":"Not entered","Last observation":"Not connected"}
]),use_container_width=True,hide_index=True)
st.caption("Experimental decision-support concept, not a veterinary diagnostic tool. Always seek veterinary advice.")
