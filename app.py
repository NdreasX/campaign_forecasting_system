import streamlit as st
import pandas as pd
import plotly.express as px
from app_utils.setup_artifacts import check_and_generate_artifacts
from app_utils.data_loader import load_demo_data, load_demo_metadata
from app_utils.forecasting import generate_forecast_recursive, run_scenario_simulations
from app_utils.dashboard import render_dashboard
from app_utils.constants import FUNNELS, HORIZONS, SCENARIOS, FUNNEL_DESCRIPTIONS


st.set_page_config(page_title="Campaign Navigator — Demo", page_icon="🎯", layout="wide", initial_sidebar_state="collapsed")
check_and_generate_artifacts()
st.title("📊 Campaign Forecasting System")
st.caption("Demo publik berbasis data dan model sintetis; bukan data atau model perusahaan.")
st.info("Seluruh data dan model dalam repository ini dibuat secara sintetis untuk demonstrasi teknis. Angka bukan hasil riset dan bukan representasi performa bisnis nyata.")

try:
    df = load_demo_data()
    metadata = load_demo_metadata()
except FileNotFoundError:
    st.error("Artefak demo belum tersedia. Jalankan scripts/generate_demo_data.py lalu scripts/train_demo_models.py.")
    st.stop()

with st.expander("📘 Panduan Penggunaan", expanded=True):
    st.markdown(
    """
    1. Pelajari pola dataset sintetis pada tab EDA.
    2. Lihat arsitektur model pada tab Model & Performance.
    3. Masukkan budget, funnel, tanggal, dan horizon.
    4. Pilih forecast baseline atau bandingkan skenario budget.
    """
)
with st.expander("📋 Baca: Asumsi & Batasan Sistem  — klik untuk buka/tutup"):
    st.warning(
        "1. Forecast berdasar pola historis, bukan kondisi pasar masa depan\n"
        "2. Faktor eksternal (kompetitor, perubahan algoritma/platform, event mendadak) belum dimodelkan\n"
        "3. Hanya tersedia horizon 1, 3, dan 7 hari\n"
        "4. Gunakan sebagai alat bantu keputusan, bukan representasi pasti masa depan\n"
        "5. Keandalan prediksi menurun seiring bertambahnya horizon (lihat tabel performa di atas)\n"
        "6. Model dilatih dari data historis campaign Meta Ads brand/produk tertentu — hasil bisa kurang akurat "
        "jika diterapkan ke brand, industri, atau platform iklan lain yang karakteristiknya sangat berbeda\n"
        "7. Insight kecukupan & efisiensi budget di tab Forecast Results dihitung dari perbandingan statistik "
        "(persentil) terhadap data historis funnel yang sama — bukan optimisasi budget yang menjamin hasil terbaik"
    )

st.checkbox("✅ Saya memahami asumsi & limitasi sistem forecasting ini.", key="agree_terms")
if not st.session_state.get("agree_terms"):
    st.caption("⚠️ Centang kotak di atas untuk mengaktifkan tombol Generate Forecast di sidebar.")
    st.stop()

st.divider()

eda_tab, info_tab, forecast_tab = st.tabs(["📊 Data Understanding (EDA)", "🧠 Model & Performance", "⚙️ Campaign Configuration"])
with eda_tab:
    st.header("Analisis dataset demo")
    st.caption("Pola berikut hanya menggambarkan data sintetis.")
    stats = df.groupby("funnel")[["CTR", "CPC"]].mean().reset_index()
    a, b = st.columns(2)
    a.plotly_chart(px.bar(stats, x="funnel", y="CPC", color="funnel", title="Rata-rata CPC per Funnel"), use_container_width=True)
    b.plotly_chart(px.bar(stats, x="funnel", y="CTR", color="funnel", title="Rata-rata CTR per Funnel"), use_container_width=True)
    sample = df.sample(min(200, len(df)), random_state=42)
    st.plotly_chart(px.scatter(sample, x="spend", y="clicks", color="funnel", trendline="ols", title="Spend vs Clicks — data sintetis"), use_container_width=True)
with info_tab:
    st.header("Arsitektur mesin prediksi")
    st.markdown("""
    1. Input budget, funnel, tanggal, dan horizon.
    2. Feature engineering membentuk input model.
    3. Random Forest demo memprediksi CTR dan CPC.
    4. Penyesuaian kalender dan aturan budget diterapkan.
    5. Estimasi spend dihitung menggunakan absorption rate.
    6. **Clicks dihitung secara matematis: Estimated Spend / Predicted CPC.**
    """)
    st.warning("Model demo ini berbeda dari model penelitian. Dataset sintetis tidak dapat digunakan untuk menyimpulkan akurasi penelitian atau performa campaign nyata.")
    st.caption("Implementasi demo tidak menghitung atau menampilkan confidence interval.")
with forecast_tab:
    st.header("Pengaturan iklan")
    c1, c2, c3, c4 = st.columns(4)
    budget = c1.number_input("Baseline Budget (IDR)", min_value=10000, value=1000000, step=50000)
    funnel = c2.selectbox("Target Funnel", FUNNELS)
    horizon = c3.selectbox("Durasi (hari)", HORIZONS)
    start_date = c4.date_input("Tanggal Mulai")
    st.caption(FUNNEL_DESCRIPTIONS[funnel])
    single = st.checkbox("Jalankan satu skenario (baseline)", value=True)
    selected = list(SCENARIOS) if single else st.multiselect("Skenario budget", list(SCENARIOS), default=list(SCENARIOS))
    if st.button("🎯 Mulai Prediksi!", type="primary", use_container_width=True):
        hist = df[df.funnel == funnel]
        benchmarks = (hist.CPC.mean(), hist.CTR.mean(), hist.clicks.mean())
        if single:
            result = generate_forecast_recursive(budget, funnel, start_date, horizon, metadata, df)
            render_dashboard(result, budget, "baseline", *benchmarks)
        else:
            if not selected:
                st.warning("Pilih minimal satu skenario.")
                st.stop()
            results = run_scenario_simulations(budget, funnel, start_date, horizon, metadata, {k: SCENARIOS[k] for k in selected}, df)
            for name, result in results.items():
                scenario_budget = budget * (1 + SCENARIOS[name] / 100)
                with st.expander(f"{name} — Rp {scenario_budget:,.0f}"):
                    render_dashboard(result, scenario_budget, name, *benchmarks)
            combined = pd.concat(results.values(), ignore_index=True)
            st.subheader("Ringkasan komparatif")
            for metric in ["Clicks", "CPC", "CTR"]:
                st.plotly_chart(px.line(combined, x="Date", y=metric, color="Scenario", markers=True), use_container_width=True)
