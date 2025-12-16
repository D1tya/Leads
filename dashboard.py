import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="3D In-Vitro Lead Prioritization",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("ranked_leads.csv")

df = load_data()

st.title("3D In-Vitro Lead Prioritization Dashboard")

st.markdown("""
This application ranks biotech and pharma professionals
based on their likelihood to engage with 3D in-vitro model solutions.
""")

min_score = st.slider(
    "Minimum Probability Score",
    min_value=0,
    max_value=100,
    value=50
)

filtered_df = df[df["probability_score"] >= min_score]

st.dataframe(filtered_df, use_container_width=True)

st.download_button(
    "Download Ranked Leads (CSV)",
    filtered_df.to_csv(index=False),
    "ranked_leads.csv",
    "text/csv"
)
