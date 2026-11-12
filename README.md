# Campaign Forecasting System

Public Streamlit demonstration of a Meta Ads campaign forecasting workflow.

> **Important:** all data and model artifacts in this demo are synthetic. They are not the original research dataset, not company data, and not the models used to produce thesis results.

## Runtime flow
1. User enters budget, funnel, start date, and horizon.
2. Random Forest demo models estimate **CTR** and **CPC**.
3. Calendar and budget adjustments are applied.
4. Estimated spend is calculated using an absorption-rate rule.
5. **Clicks = Estimated Spend / Predicted CPC.** Clicks are calculated mathematically, not predicted by a separate ML model.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_demo_data.py
python scripts/train_demo_models.py
streamlit run app.py
```

## Research results vs demo
Research evaluation uses the original research workflow and approved aggregate findings. The public demo uses synthetic data and synthetic models. Keep these results separate. Do not upload original datasets, company-trained model artifacts, encoders, private metadata, campaign-level outputs, or confidential identifiers.

## Limitations
Synthetic data does not represent real campaign distributions. External auction, platform, creative, and market factors are not modeled. Horizons are 1, 3, and 7 days. The demo does not calculate confidence intervals. It is illustrative, not a real budget recommendation.
