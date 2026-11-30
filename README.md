# Campaign Forecasting System

An interactive Streamlit web application for forecasting Meta Ads campaign performance (CTR, CPC, and Clicks) across 1-, 3-, and 7-day horizons to support pre-campaign budget allocation decisions.

> **Important:** ALL data and model artifacts in this demo are synthetic. They are not the original research dataset, not company data, and not the models used to produce thesis results.

## Preview
Interactive dashboard preview showing exploratory synthetic metrics, multi-scenario budget simulation, and comparative click projections:
<img width="1920" height="991" alt="image" src="https://github.com/user-attachments/assets/d7e8b577-d647-48b4-aa76-9e5100d8fb73" />
<img width="1920" height="991" alt="image" src="https://github.com/user-attachments/assets/64965a42-d1d7-451e-9222-09a6e1713a2f" />
<img width="1920" height="991" alt="image" src="https://github.com/user-attachments/assets/ae721558-b352-48f5-90d1-809ad87dfd32" />

## Runtime flow
1. User enters budget, funnel, start date, and horizon.
2. Random Forest demo models estimate **CTR** and **CPC**.
3. Calendar and budget adjustments are applied.
4. Estimated spend is calculated using an absorption-rate rule.
5. **Clicks = Estimated Spend / Predicted CPC.** Clicks are calculated mathematically, not predicted by a separate ML model.

## Run locally
```bash
# 1. Create and activate virtual environment
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2. Install dependencies & generate demo artifacts
pip install -r requirements.txt
python scripts/generate_demo_data.py
python scripts/train_demo_models.py

# 3. Launch app
streamlit run app.py
```

## Research results vs demo
Research evaluation uses the original research workflow and approved aggregate findings, while this public demo uses synthetic data and synthetic models—keep these results separate. To ensure data privacy and confidentiality, this repository excludes all proprietary datasets, production model artifacts, encoders, campaign-level outputs, and confidential identifiers.

## Limitations
Synthetic data does not represent real campaign distributions. External auction, platform, creative, and market factors are not modeled. Horizons are 1, 3, and 7 days. The demo does not calculate confidence intervals. It is illustrative, not a real budget recommendation.
