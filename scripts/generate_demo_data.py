from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/demo/grouped_df_aggregate_demo.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)
def main():
    rng = np.random.default_rng(2026)
    dates = pd.date_range("2025-01-01", periods=365)
    ctr_base = {"awareness":.010, "conversion":.006, "engagement":.018, "session":.012}
    cpc_base = {"awareness":420, "conversion":1150, "engagement":260, "session":580}
    rows = []
    for funnel in ctr_base:
        for i in range(1, 9):
            for date in dates:
                spend = max(10000, rng.uniform(250000, 2500000) * rng.lognormal(0,.12))
                weekend = date.dayofweek >= 5
                ctr = ctr_base[funnel] * (1.06 if weekend else 1) * rng.lognormal(0,.12)
                cpc = cpc_base[funnel] * (1.04 if weekend else 1) * rng.lognormal(0,.1)
                clicks = max(1, int(spend/cpc))
                impressions = int(clicks/ctr)
                rows.append({
                    "ad_set":f"DEMO_{funnel.upper()}_{i:02d}", "day":date.strftime("%Y-%m-%d"),
                    "impressions":impressions, "reach":int(impressions*rng.uniform(.55,.82)),
                    "spend":round(spend,2), "clicks":clicks, "funnel":funnel,
                    "cta":["Learn More","Shop Now","Sign Up"][i%3], "brand":f"DemoBrand_{i%3+1}",
                    "CTR":ctr, "CPC":cpc, "month":date.month, "quarter":date.quarter,
                    "week":int(date.isocalendar().week), "day_of_week":date.dayofweek,
                    "is_weekend":int(weekend), "holiday":0
                })
    pd.DataFrame(rows).to_csv(OUT,index=False)
    print(f"Created {OUT}")
if __name__ == "__main__": main()
