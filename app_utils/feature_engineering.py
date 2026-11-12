import pandas as pd
def build_input_features(budget, funnel, date, stats, encoders, cols, ctr_lag, cpc_lag, clicks_lag):
    date = pd.to_datetime(date)
    row = {
        "impressions": budget * stats["impressions_ratio"], "reach": budget * stats["reach_ratio"], "spend": budget,
        "brand_enc": encoders["brand"].transform([stats["brand_mode"]])[0],
        "cta_enc": encoders["cta"].transform([stats["cta_mode"]])[0],
        "funnel_enc": encoders["funnel"].transform([funnel])[0],
        "month": date.month, "quarter": date.quarter, "week": int(date.isocalendar().week),
        "day_of_week": date.dayofweek, "is_weekend": int(date.dayofweek >= 5), "holiday": 0,
        "CTR_lag_1": ctr_lag, "CPC_lag_1": cpc_lag, "clicks_lag_1": clicks_lag
    }
    for col in cols:
        row.setdefault(col, 0)
    return pd.DataFrame([row])[cols]
