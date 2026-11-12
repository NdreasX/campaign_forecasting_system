from pathlib import Path
import joblib
import streamlit as st
MODEL_DIR = Path(__file__).resolve().parents[1] / "models/demo"
@st.cache_resource
def load_model(metric, horizon):
    if metric not in {"ctr", "cpc"} or horizon not in {1, 3, 7}:
        raise ValueError("Metrik atau horizon tidak didukung.")
    return joblib.load(MODEL_DIR / f"{metric}_t{horizon}_demo.joblib")["model"]
