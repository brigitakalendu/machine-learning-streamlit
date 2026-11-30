import os
import pandas as pd
import streamlit as st

st.title("st.table - Data Wholesale Customer B2B")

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

st.subheader("Cuplikan 5 Baris Pertama Data")
st.table(df.head(5))

if {"Tipe_Pelanggan", "Total_Belanja"}.issubset(df.columns):
  st.subheader("Tabel Rata-Rata Total Belanja per Tipe Pelanggan B2B")
  rata_tipe = (
      df.groupby("Tipe_Pelanggan")["Total_Belanja"]
      .mean()
      .sort_values(ascending=False)
      .reset_index(name="Rata_Rata_Total_Belanja")
  )
  st.table(rata_tipe)
  