import os
import subprocess
import streamlit as st

def check_and_generate_artifacts():
    """
    Mengecek apakah file model dan data demo sudah ada.
    Jika belum ada (misalnya saat pertama kali deploy ke Streamlit Cloud),
    skrip otomatis akan menjalankan proses generate data dan training model.
    """
    model_path = "models/demo/ctr_t1_demo.joblib"
    
    if not os.path.exists(model_path):
        with st.status("🚀 Menyiapkan artefak demo (pertama kali dijalankan)...", expanded=True) as status:
            try:
                st.write("1. Menjalankan skrip generator data sintetis...")
                subprocess.run(["python", "scripts/generate_demo_data.py"], check=True)
                
                st.write("2. Melatih model machine learning demo...")
                subprocess.run(["python", "scripts/train_demo_models.py"], check=True)
                
                status.update(label="✅ Artefak demo berhasil disiapkan!", state="complete", expanded=False)
            except Exception as e:
                status.update(label="❌ Gagal menyiapkan artefak demo.", state="error")
                st.error(f"Terjadi kesalahan saat otomatisasi training: {e}")
                st.stop()