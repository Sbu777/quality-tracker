import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="Sawmill Quality Tracker", layout="wide")
st.title("🪵 Sawmill Quality Tracker - Sbusiso Malambe")
st.write("Log production, check quality, find which machine causes defects.")

st.header("1. Add New Production Record")
col1, col2, col3 = st.columns(3)
with col1:
    prod_date = st.date_input("Date", date.today())
    machine = st.selectbox("Machine", ["Band Saw 1", "Band Saw 2", "Resaw", "Edger", "Planer", "Crosscut"])
    shift = st.selectbox("Shift", ["Day", "Night"])
with col2:
    product = st.selectbox("Product", ["Planks", "Beams", "Pallets", "Decking", "Laths"])
    total_pieces = st.number_input("Total Pieces Produced", min_value=0, value=500)
    defects = st.number_input("Defective Pieces", min_value=0, value=15)
with col3:
    defect_type = st.selectbox("Main Defect Type", ["Wane", "Warp", "Crack", "Wrong Size", "Rough Surface", "Knots"])
    moisture = st.number_input("Moisture %", min_value=0.0, value=14.0)
    grade = st.selectbox("Grade", ["A - Premium", "B - Standard", "C - Utility", "Reject"])

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=["Date","Machine","Shift","Product","Total","Defects","Defect Type","Moisture %","Grade"])

if st.button("✅ Save Record"):
    defect_rate = (defects / total_pieces * 100) if total_pieces > 0 else 0
    new_row = pd.DataFrame([{
        "Date": str(prod_date), "Machine": machine, "Shift": shift,
        "Product": product, "Total": total_pieces, "Defects": defects,
        "Defect Type": defect_type, "Moisture %": moisture, "Grade": grade,
        "Defect Rate %": round(defect_rate, 2)
    }])
    st.session_state.data = pd.concat([st.session_state.data, new_row], ignore_index=True)
    st.success(f"Saved! Defect Rate: {defect_rate:.2f}%")

st.header("2. All Records")
if len(st.session_state.data) > 0:
    st.dataframe(st.session_state.data, use_container_width=True)
    st.header("3. Quality Dashboard")
    total = st.session_state.data["Total"].sum()
    total_def = st.session_state.data["Defects"].sum()
    avg_rate = (total_def / total * 100) if total > 0 else 0
    avg_moist = st.session_state.data["Moisture %"].mean()
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Pieces", f"{int(total):,}")
    k2.metric("Total Defects", f"{int(total_def):,}")
    k3.metric("Overall Defect Rate", f"{avg_rate:.2f}%")
    k4.metric("Avg Moisture", f"{avg_moist:.1f}%")
    if avg_rate > 5:
        st.error("⚠️ Defect rate is HIGH - check machines below")
    elif avg_rate > 3:
        st.warning("⚠️ Defect rate is MEDIUM - watch closely")
    else:
        st.success("✅ Defect rate is GOOD - quality is under control")
    c1, c2 = st.columns(2)
    with c1:
        fig1 = px.bar(st.session_state.data, x="Machine", y="Defects", color="Machine", title="Defects by Machine - Which machine is worst?")
        st.plotly_chart(fig1, use_container_width=True)
    with c2:
        fig2 = px.pie(st.session_state.data, names="Defect Type", values="Defects", title="Defect Types - What is the main problem?")
        st.plotly_chart(fig2, use_container_width=True)
    csv = st.session_state.data.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download Report as CSV", csv, "quality_report.csv", "text/csv")
else:
    st.info("No records yet. Add one above to see the dashboard.")
st.caption("Built by Sbusiso Malambe | BSc Forestry & Wood Science | Python + Streamlit")
