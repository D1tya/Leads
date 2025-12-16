import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="3D In-Vitro Lead Prioritization",
    layout="wide"
)

df = pd.read_csv("ranked_leads.csv")

st.title("3D In-Vitro Lead Prioritization Dashboard")

st.markdown(
    """
    This dashboard ranks biotech and pharma professionals based on
    their likelihood to engage with 3D in-vitro model solutions.
    """
)

min_score = st.slider("Minimum Probability Score", 0, 100, 50)

filtered_df = df[df["probability_score"] >= min_score]

st.dataframe(filtered_df, use_container_width=True)

st.download_button(
    "Download CSV",
    filtered_df.to_csv(index=False),
    "ranked_leads.csv",
    "text/csv"
)
