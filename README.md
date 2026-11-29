# quality-tracker
Sawmill Quality Tracker — Track production, defect rate, moisture &amp; grade by machine to reduce waste and improve timber quality. Built with Python + Streamlit.
# 🪵 Sawmill Quality Tracker

A Quality Control dashboard for sawmills to track production, find which machine causes the most defects, and reduce waste.

Built by **Sbusiso Malambe** | BSc Forestry & Wood Science

### Live App
👉 [Click here to try the app](PASTE-YOUR-STREAMLIT-LINK-HERE)

### What it does
- Log daily production by Machine, Shift, Product & Grade
- Auto-calculates Defect Rate % 
- Tracks Moisture % — warns if too high for drying
- Dashboard shows Total Pieces, Total Defects, Overall Defect Rate
- Charts: Defects by Machine & Defect Types
- Alerts: Green = Good (<3%), Yellow = Watch (3-5%), Red = High (>5%)
- Download Quality Report as CSV for managers

### Why it matters
In a sawmill, a 5% defect rate on 10,000 planks = 500 planks wasted.
This tool helps the Quality Controller spot the problem machine early and fix it before the whole shift is wasted.

### How to run locally
```bash
python -m pip install --user streamlit pandas plotly
python -m streamlit run app.py
