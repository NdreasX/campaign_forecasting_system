import streamlit as st
import plotly.graph_objects as go
import pandas as pd

def _chart(df, metric, benchmark, higher=True):
    colors = []
    for v in df[metric]:
        if higher:
            colors.append("#F44336" if v < benchmark*.8 else "#4CAF50" if v > benchmark*1.1 else "#2196F3")
        else:
            colors.append("#F44336" if v > benchmark*1.2 else "#4CAF50" if v < benchmark*.9 else "#2196F3")
    fig = go.Figure(go.Bar(x=pd.to_datetime(df.Date).dt.strftime("%d %b"), y=df[metric], marker_color=colors))
    fig.add_hline(y=benchmark, line_dash="dash", line_color="#FFC107", annotation_text="Rata-rata historis demo")
    fig.update_layout(template="plotly_dark", title=metric, showlegend=False)
    return fig

def render_dashboard(df, budget, scenario, hist_cpc, hist_ctr, hist_clicks):
    ctr, cpc, clicks = df.CTR.mean(), df.CPC.mean(), df.Clicks.mean()
    spend = df["Estimated Spend"].mean()
    a,b,c,d = st.columns(4)
    a.metric("Est. CTR", f"{ctr*100:.2f}%")
    b.metric("Est. CPC", f"Rp {cpc:,.0f}")
    c.metric("Est. Clicks", f"{clicks:,.0f}")
    d.metric("Est. Spend", f"Rp {spend:,.0f}")
    ratio = spend / budget * 100 if budget else 0
    if ratio < 70: st.warning(f"Penyerapan budget demo: {ratio:.1f}%")
    elif ratio > 95: st.error(f"Penyerapan budget demo: {ratio:.1f}%")
    else: st.success(f"Penyerapan budget demo: {ratio:.1f}%")
    x,y = st.columns(2)
    x.plotly_chart(_chart(df, "Clicks", hist_clicks, True), use_container_width=True, key=f"clicks_{scenario}")
    y.plotly_chart(_chart(df, "CPC", hist_cpc, False), use_container_width=True, key=f"cpc_{scenario}")
