
import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
import pandas as pd
from database.db import get_connection
from datetime import datetime

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Pulse | Market Sentiment",
    layout="wide"
)

# -------------------- HEADER --------------------
st.markdown(
    "<h1 style='text-align:center;'>📊 Pulse — Real-Time Market Sentiment</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='text-align:center;color:gray;'>Live NLP-powered sentiment from market news & social data</p>",
    unsafe_allow_html=True
)

st.divider()

# -------------------- DATABASE LOAD --------------------
conn = get_connection()

query = """
SELECT ticker, sentiment, score, timestamp
FROM sentiment
ORDER BY timestamp DESC
LIMIT 300
"""

df = pd.read_sql(query, conn)
conn.close()

if df.empty:
    st.warning("No data yet. Start the ingestion stream.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp")

# -------------------- SIDEBAR --------------------
st.sidebar.header("🔍 Filters")

ticker = st.sidebar.selectbox(
    "Select Stock Ticker",
    sorted(df["ticker"].unique())
)

filtered = df[df["ticker"] == ticker]

# -------------------- METRICS --------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered))
col2.metric("Latest Sentiment", filtered.iloc[-1]["sentiment"])
col3.metric(
    "Latest Score",
    round(filtered.iloc[-1]["score"], 3)
)

st.divider()

# -------------------- SENTIMENT OVER TIME --------------------
st.subheader(f"📈 Sentiment Score Over Time — {ticker}")
st.line_chart(
    filtered.set_index("timestamp")["score"],
    height=300
)

# -------------------- SENTIMENT DISTRIBUTION --------------------
st.subheader(f"📊 Sentiment Distribution — {ticker}")
sentiment_counts = filtered["sentiment"].value_counts()

st.bar_chart(sentiment_counts)

# -------------------- LIVE TABLE --------------------
st.subheader("🧾 Latest Predictions")

st.dataframe(
    filtered.tail(20)[["timestamp", "sentiment", "score"]],
    use_container_width=True
)

# -------------------- AUTO REFRESH --------------------
st.markdown(
    "<meta http-equiv='refresh' content='5'>",
    unsafe_allow_html=True
)
