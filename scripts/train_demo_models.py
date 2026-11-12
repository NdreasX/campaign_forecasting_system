from pathlib import Path
import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT/"data/demo/grouped_df_aggregate_demo.csv", parse_dates=["day"]).sort_values(["ad_set","day"])
OUT = ROOT/"models/demo"
OUT.mkdir(parents=True, exist_ok=True)
encoders = {}
for col in ["brand","cta","funnel"]:
    encoders[col] = LabelEncoder().fit(df[col].astype(str))
    df[col+"_enc"] = encoders[col].transform(df[col].astype(str))
g = df.groupby("ad_set")
for col in ["CTR","CPC","clicks"]:
    df[col+"_lag_1"] = g[col].shift(1)
for col in ["CTR_lag_1","CPC_lag_1","clicks_lag_1"]:
    df[col] = df.groupby("ad_set")[col].transform(lambda s:s.fillna(s.median()))
FEATURES = ["impressions","reach","spend","brand_enc","cta_enc","funnel_enc","month","quarter","week","day_of_week","is_weekend","holiday","CTR_lag_1","CPC_lag_1","clicks_lag_1"]
stats = {
 "impressions_ratio":float((df.impressions/df.spend).median()),
 "reach_ratio":float((df.reach/df.spend).median()),
 "brand_mode":str(df.brand.mode().iloc[0]), "cta_mode":str(df.cta.mode().iloc[0]),
 "ctr_mean":float(df.CTR.mean()), "cpc_mean":float(df.CPC.mean()), "clicks_mean":float(df.clicks.mean())
}
joblib.dump({"stats":stats,"feature_cols":FEATURES,"encoders":encoders},OUT/"demo_metadata.joblib")
for h in [1,3,7]:
    for metric in ["CTR","CPC"]:
        target = df.groupby("ad_set")[metric].shift(-h)
        valid = target.notna()
        model = RandomForestRegressor(n_estimators=100,min_samples_leaf=3,random_state=100+h,n_jobs=-1)
        model.fit(df.loc[valid,FEATURES],target.loc[valid])
        joblib.dump({"model":model},OUT/f"{metric.lower()}_t{h}_demo.joblib")
        print("trained",metric,h)
