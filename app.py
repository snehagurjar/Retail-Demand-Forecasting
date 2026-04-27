import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Retail Demand Dashboard",
    page_icon="🛒",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}

h1, h2, h3 {
    color: #1f4e79;
    font-weight: 700;
}

div[data-testid="metric-container"] {
    background-color: white;
    border: 1px solid #e6e6e6;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.08);
    text-align: center;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    background-color: #1f4e79;
    color: white;
    font-weight: bold;
    height: 45px;
}

.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
model = joblib.load("retail_model.pkl")

# ---------------- HEADER ----------------
st.title("🛒 Smart Retail Demand Forecasting System")
st.write("Predict product demand and manage inventory in a simple way.")

# ---------------- STORE MAP ----------------
store_map = {
    "Bhopal Store": 1,
    "Indore Store": 2,
    "Delhi Store": 3,
    "Mumbai Store": 4,
    "Pune Store": 5
}

# ---------------- PRODUCT CATEGORY ----------------
dept_map = {
    "Grocery": 1,
    "Electronics": 5,
    "Clothing": 10,
    "Home Essentials": 15,
    "Pharmacy": 20
}

# ---------------- INPUTS ----------------
col1, col2 = st.columns(2)

with col1:
    store = st.selectbox("🏬 Select Store", list(store_map.keys()))
    category = st.selectbox("📦 Product Category", list(dept_map.keys()))
    current_stock = st.number_input("📦 Current Stock Units", 0, 5000, 300)

with col2:
    holiday = st.selectbox("🎉 Holiday Season?", ["No", "Yes"])
    promo = st.selectbox("💸 Promotion Running?", ["No", "Yes"])
    month = st.slider("📅 Select Month", 1, 12, 1)

holiday_val = True if holiday == "Yes" else False
markdown = 500 if promo == "Yes" else 0

# ---------------- PREDICTION ----------------
if st.button("🔮 Predict Demand"):

    data = pd.DataFrame([{
        "Store": store_map[store],
        "Dept": dept_map[category],
        "IsHoliday": holiday_val,
        "Temperature": 50,
        "Fuel_Price": 2.5,
        "MarkDown1": markdown,
        "MarkDown2": 0,
        "MarkDown3": 0,
        "MarkDown4": 0,
        "MarkDown5": 0,
        "CPI": 200,
        "Unemployment": 7,
        "Size": 150000,
        "Year": 2012,
        "Month": month,
        "Week": month * 4,
        "Day": 1,
        "Type_B": 0,
        "Type_C": 0
    }])

    prediction = model.predict(data)[0]

    # ---------------- DEMAND LEVEL ----------------
    if prediction > 20000:
        demand = "High"
    elif prediction > 10000:
        demand = "Medium"
    else:
        demand = "Low"

    reorder_qty = max(0, round(prediction - current_stock))

    # ---------------- KPI CARDS ----------------
    st.subheader("📊 Dashboard Summary")

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric("📈 Predicted Sales", round(prediction))

    with k2:
        st.metric("🔥 Demand Level", demand)

    with k3:
        st.metric("📦 Current Stock", current_stock)

    with k4:
        st.metric("🚚 Reorder Qty", reorder_qty)

    st.markdown("---")

    # ---------------- RESULT SECTION ----------------
    st.subheader("📌 Prediction Result")

    st.success(f"Expected Weekly Sales: {round(prediction)} units")

    if demand == "High":
        st.warning("🔥 High Demand Expected")
    elif demand == "Medium":
        st.info("📊 Medium Demand Expected")
    else:
        st.info("📉 Low Demand Expected")

    if reorder_qty > 0:
        st.error(f"⚠ Reorder Needed: {reorder_qty} units")
    else:
        st.success("✅ Current Stock is Sufficient")

    st.markdown("---")

    # ---------------- CHARTS ----------------
    st.subheader("📊 Business Insights Dashboard")

    # Chart 1 Monthly Trend
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    trend = [prediction * (0.75 + i*0.03) for i in range(12)]

    fig1, ax1 = plt.subplots(figsize=(10,4))
    ax1.plot(months, trend, marker="o", linewidth=2)
    ax1.set_title("Monthly Demand Trend")
    ax1.set_ylabel("Sales")
    st.pyplot(fig1)

    # Chart 2 Category Comparison
    categories = ["Grocery","Electronics","Clothing","Home","Pharmacy"]
    values = [18000, 12000, 9000, 14000, 10000]

    fig2, ax2 = plt.subplots(figsize=(8,4))
    ax2.bar(categories, values)
    ax2.set_title("Category Sales Comparison")
    st.pyplot(fig2)

    # Chart 3 Store Comparison
    stores = ["Bhopal","Indore","Delhi","Mumbai","Pune"]
    store_sales = [15000, 17000, 22000, 25000, 19000]

    fig3, ax3 = plt.subplots(figsize=(8,4))
    ax3.bar(stores, store_sales)
    ax3.set_title("Store Performance")
    st.pyplot(fig3)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Built with Machine Learning + Streamlit")