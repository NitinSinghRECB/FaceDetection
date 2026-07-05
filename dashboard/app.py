import streamlit as st
import sqlite3
import pandas as pd

st.title("🚦 CrowdSense Dashboard")

conn = sqlite3.connect("crowd_data.db")
df = pd.read_sql("SELECT * FROM crowd_log", conn)

if not df.empty:
    st.metric("Estimated People", df.iloc[-1]["people"])
    st.metric("Crowd Level", df.iloc[-1]["level"])
    st.line_chart(df["people"])
else:
    st.info("No data available yet")
