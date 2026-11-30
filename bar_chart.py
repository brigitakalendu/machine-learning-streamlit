import os
import pandas as pd
import streamlit as st

st.title("st.bar_chart - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

if csv_path is None:
  st.error("File 'hasil_klasterisasi_wholesale_customer_b2b.csv' tidak ditemukan.")
  st.stop()

df = pd.read_csv(csv_path)

st.subheader("1. Bar Chart Rata-Rata Total Belanja per Tipe Pelanggan B2B")
rata_b2b = pd.DataFrame({
    "Tipe_Pelanggan": [
        "Restoran",
        "Supermarket",
        "Kafe",
        "Distributor",
        "Toko Kelontong",
    ],
    "Rata_Rata_Belanja": [35162.03, 34994.14, 34943.96, 34046.57, 33805.67],
}).set_index("Tipe_Pelanggan")
st.bar_chart(rata_b2b)

st.subheader("2. Bar Chart Fitur Numerik (15 Baris Pertama)")
numeric_cols = df.select_dtypes(include="number").columns.tolist()
if numeric_cols:
  st.bar_chart(df[numeric_cols].head(15))