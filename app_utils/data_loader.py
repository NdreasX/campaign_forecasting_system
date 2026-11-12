from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
@st.cache_data
def load_demo_data():
    return pd.read_csv(ROOT / "data/demo/grouped_df_aggregate_demo.csv", parse_dates=["day"]).sort_values(["ad_set", "day"])
@st.cache_resource
def load_demo_metadata():
    return joblib.load(ROOT / "models/demo/demo_metadata.joblib")
