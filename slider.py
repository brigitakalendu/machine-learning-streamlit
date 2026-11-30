import os
import pandas as pd
import streamlit as st

st.title("st.slider - Wholesale Customer B2B")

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

st.subheader("1. Slider Jumlah Baris Data B2B")
jumlah_baris = st.slider(
    "Pilih jumlah baris yang ditampilkan:",
    min_value=1,
    max_value=min(100, len(df)),
    value=min(10, len(df)),
)
st.write(f"Jumlah baris terpilih: **{jumlah_baris}**")
st.dataframe(df.head(jumlah_baris), width="stretch")

st.subheader("2. Range Slider & Slider Desimal")
rentang_indeks = st.slider(
    "Pilih rentang indeks baris:",
    min_value=0,
    max_value=max(1, len(df) - 1),
    value=(0, min(9, max(1, len(df) - 1))),
)
st.write(
    f"Rentang indeks terpilih: **{rentang_indeks[0]}** s.d."
    f" **{rentang_indeks[1]}**"
)

bobot_simulasi = st.slider(
    "Pilih faktor pengali simulasi (0.0 - 1.0):",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05,
)
st.write(f"Nilai faktor simulasi terpilih: **{bobot_simulasi}**")