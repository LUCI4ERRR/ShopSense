import streamlit as st
from utils.predictor import predict_customer

# Page config
st.set_page_config(page_title="ShopSense", layout="wide")

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ===== HEADER =====
st.markdown('<div class="header">', unsafe_allow_html=True)
st.markdown("## 🛍️ ShopSense")
st.caption("AI-Powered Customer Intelligence Dashboard")
st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# ===== INPUT SECTION =====
st.markdown('<div class="section-title">Enter Customer Data</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1,1,1])

with col1:
    recency = st.number_input("Recency (days)", min_value=0, value=0)

with col2:
    frequency = st.number_input("Frequency (purchases)", min_value=0, value=0)

with col3:
    st.write("")  # spacing
    analyze = st.button("Analyze 🚀")

st.divider()

# ===== RESULTS =====
if analyze:

    cluster, loyalty, spending = predict_customer(recency, frequency)

    cluster_text = ["💎 Premium", "🛒 Regular", "⚠️ At Risk", "💸 Low Value"]
    loyalty_text = "Likely to Return" if loyalty == 1 else "At Risk"

    st.markdown('<div class="section-title">Insights</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="card">
            <div class="metric">{cluster_text[cluster]}</div>
            <div class="metric-label">Customer Segment</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="card">
            <div class="metric">{loyalty_text}</div>
            <div class="metric-label">Loyalty Prediction</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="card">
            <div class="metric">₹{spending}</div>
            <div class="metric-label">Estimated Spending</div>
        </div>
        """, unsafe_allow_html=True)