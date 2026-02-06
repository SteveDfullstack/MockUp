import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI Inflation Risk Management",
    layout="wide"
)

st.title("📉 AI-Based Money Devaluation Risk Management")
st.caption("Prototype for Insurance Inflation & FX Risk")

# -------------------------
# MOCK ECONOMIC VARIABLES
# -------------------------
inflation_rate = 28.3
fx_depreciation = 35.0

# Simple rule-based risk score (mock AI logic)
if inflation_rate > 25 or fx_depreciation > 30:
    risk_level = "HIGH"
    risk_color = "🔴"
elif inflation_rate > 15:
    risk_level = "MEDIUM"
    risk_color = "🟠"
else:
    risk_level = "LOW"
    risk_color = "🟢"

# -------------------------
# DASHBOARD SECTION
# -------------------------
st.subheader("📊 Inflation Risk Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Inflation Rate (%)", inflation_rate)
col2.metric("FX Depreciation (%)", fx_depreciation)
col3.metric("Risk Level", f"{risk_color} {risk_level}")

st.markdown("---")

# -------------------------
# UNDERINSURED POLICIES
# -------------------------
st.subheader("⚠️ Underinsured Policy Detection")

policy_data = {
    "Policy ID": ["MTR-001", "HLT-014", "PRP-078"],
    "Product": ["Vehicle", "Health", "Property"],
    "Original Sum Assured (₦)": [3_000_000, 1_200_000, 10_000_000],
    "Current Real Value (₦)": [1_900_000, 780_000, 6_200_000],
}

df = pd.DataFrame(policy_data)

df["Value Erosion (%)"] = (
    (df["Original Sum Assured (₦)"] - df["Current Real Value (₦)"])
    / df["Original Sum Assured (₦)"] * 100
).round(1)

df["Status"] = df["Value Erosion (%)"].apply(
    lambda x: "Top-Up Required" if x > 30 else "Monitor"
)

st.dataframe(df, use_container_width=True)

st.info(
    "Policies are automatically flagged when inflation significantly erodes real coverage value."
)

st.markdown("---")

# -------------------------
# CLAIMS COST FORECAST
# -------------------------
st.subheader("📈 Claims Cost Inflation Forecast")

months = pd.date_range(start="2026-01-01", periods=12, freq="M")
nominal_claims = np.linspace(5, 6, 12)
inflation_adjusted_claims = nominal_claims * np.linspace(1.0, 1.5, 12)

fig, ax = plt.subplots()
ax.plot(months, nominal_claims, label="Nominal Claims Cost")
ax.plot(months, inflation_adjusted_claims, label="Inflation-Adjusted Cost")
ax.set_xlabel("Time")
ax.set_ylabel("Claims Cost (₦ Millions)")
ax.legend()

st.pyplot(fig)

st.warning(
    "Without inflation-aware pricing and reserving, real claims costs rise faster than premiums."
)

# -------------------------
# FOOTER
# -------------------------
st.caption(
    "Note: This is a prototype using simulated data. In production, live CPI, FX, and claims data would power the AI models."
)
