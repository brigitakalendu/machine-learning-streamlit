import os
import pandas as pd
import streamlit as st

st.title("st.select_slider - Wholesale Customer B2B")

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

st.subheader("1. Select Slider Tipe Pelanggan B2B")
opsi_pelanggan = [
    "Restoran",
    "Supermarket",
    "Kafe",
    "Distributor",
    "Toko Kelontong",
]
pilih_pelanggan = st.select_slider(
    "Geser untuk memilih Tipe Pelanggan B2B:",
    options=opsi_pelanggan,
    value="Restoran",
)
st.write(f"Tipe pelanggan yang dipilih: **{pilih_pelanggan}**")

st.subheader("2. Select Slider Rentang Jumlah Baris")
maks_baris = min(30, len(df))
if maks_baris >= 2:
  opsi_baris = list(range(1, maks_baris + 1))
  nilai_awal = min(10, maks_baris)
  pilih_baris = st.select_slider(
      "Geser untuk memilih jumlah baris data:",
      options=opsi_baris,
      value=nilai_awal,
  )
  st.write(f"Jumlah baris terpilih: **{pilih_baris}**")
  st.dataframe(df.head(pilih_baris), width="stretch")
else:
  st.dataframe(df, width="stretch")