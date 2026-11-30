import os
import pandas as pd
import streamlit as st

st.title("st.metric - Ringkasan Wholesale Customer B2B")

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

st.subheader("Metrik Utama Dataset")
col1, col2, col3 = st.columns(3)
col1.metric(label="Jumlah Pelanggan (Baris)", value=df.shape[0])
col2.metric(label="Jumlah Fitur / Kolom", value=df.shape[1])

numeric_cols = df.select_dtypes(include="number").columns.tolist()
if numeric_cols:
  kol_utama = numeric_cols[0]
  rata_utama = df[kol_utama].mean()
  col3.metric(
      label=f"Rata-Rata {kol_utama}",
      value=f"{rata_utama:,.2f}",
      delta=f"Maks: {df[kol_utama].max():,.2f}",
  )

st.divider()
st.subheader("Contoh Metrik Statis dengan Delta")
m1, m2 = st.columns(2)
m1.metric(label="Restoran", value="35,162.03", delta="Tertinggi")
m2.metric(label="Toko Kelontong", value="33,805.67", delta="-1,356.36")