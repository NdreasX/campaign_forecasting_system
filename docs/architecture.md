# Architecture
Streamlit UI (`app.py`) calls separate modules for data loading, feature engineering, model loading, recursive forecasting, charts, and dashboard rendering. CTR and CPC use synthetic Random Forest models. Clicks are calculated from estimated spend divided by predicted CPC.
