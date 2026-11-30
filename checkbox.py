import os
import pandas as pd
import streamlit as st

st.title("st.checkbox, st.radio & st.selectbox - B2B")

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

st.subheader("1. Komponen Checkbox, Radio & Selectbox")
tampilkan_data = st.checkbox(
    "Tampilkan data Wholesale Customer B2B", value=True
)
mode_klaster = st.radio(
    "Pilih mode informasi klaster:",
    ("Ringkasan Dataset", "Info Kolom & Ukuran Data"),
)
tipe_pelanggan = st.selectbox(
    "Pilih Tipe Pelanggan B2B:",
    ("Restoran", "Supermarket", "Kafe", "Distributor", "Toko Kelontong"),
)

st.write(f"Tipe pelanggan terpilih: **{tipe_pelanggan}**")

if tampilkan_data:
  if mode_klaster == "Ringkasan Dataset":
    st.dataframe(df.head(10), width="stretch")
  else:
    st.write(
        f"Jumlah baris: **{len(df)}**, jumlah kolom: **{len(df.columns)}**"
    )
    st.write("Daftar kolom:", df.columns.tolist())