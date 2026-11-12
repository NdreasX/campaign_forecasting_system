import pandas as pd
from app_utils.model_loader import load_model
from app_utils.feature_engineering import build_input_features

def generate_forecast_recursive(budget, funnel, start_date, horizon, metadata, historical_df):
    start = pd.to_datetime(start_date)
    dates = pd.date_range(start, periods=horizon)
    ctr_model, cpc_model = load_model("ctr", horizon), load_model("cpc", horizon)
    hist = historical_df[historical_df.funnel == funnel]
    stats = metadata["stats"]
    ctr_base = float(hist.CTR.mean()) if not hist.empty else stats["ctr_mean"]
    cpc_base = float(hist.CPC.mean()) if not hist.empty else stats["cpc_mean"]
    lag_ctr, lag_cpc, lag_clicks = ctr_base, cpc_base, stats["clicks_mean"]
    ctr_dow = {0:.95, 1:.98, 2:1, 3:1, 4:1.02, 5:1.08, 6:1.05}
    cpc_dow = {0:.98, 1:.98, 2:1, 3:1, 4:1.02, 5:1.05, 6:1.03}
    rows = []
    for date in dates:
        x = build_input_features(budget, funnel, date, stats, metadata["encoders"], metadata["feature_cols"], lag_ctr, lag_cpc, lag_clicks)
        ctr = max(.0001, float(ctr_model.predict(x)[0])) * ctr_dow[date.dayofweek]
        cpc = max(10, float(cpc_model.predict(x)[0])) * cpc_dow[date.dayofweek]
        if budget > 5_000_000:
            penalty = (budget / 5_000_000) ** .2
            ctr, cpc = ctr / penalty, cpc * penalty
        absorption = min(1.05, max(.3, (ctr / max(ctr_base, .0001)) * .85))
        estimated_spend = budget * absorption
        # Clicks adalah kalkulasi matematis, bukan prediksi model ML.
        clicks = estimated_spend / cpc if cpc > 0 else 0
        rows.append({"Date": date, "CTR": ctr, "CPC": cpc, "Clicks": clicks, "Estimated Spend": estimated_spend})
        lag_ctr, lag_cpc, lag_clicks = ctr, cpc, clicks
    return pd.DataFrame(rows)

def run_scenario_simulations(budget, funnel, start, horizon, metadata, adjustments, historical_df):
    output = {}
    for name, pct in adjustments.items():
        adjusted = budget * (1 + pct / 100)
        frame = generate_forecast_recursive(adjusted, funnel, start, horizon, metadata, historical_df)
        frame["Scenario"] = name
        output[name] = frame
    return output
