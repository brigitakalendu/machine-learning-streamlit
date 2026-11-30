import os
import pandas as pd
import streamlit as st

st.title("Perintah st.button - Wholesale Customer B2B")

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

st.subheader("1. Tombol Dasar st.button")
if st.button("Klik untuk Menyapa"):
  st.success("Tombol 'Klik untuk Menyapa' berhasil ditekan!")

st.subheader("2. Memicu Tampilan Data B2B dengan st.button")
if st.button("Tampilkan 10 Baris Pertama Dataset B2B"):
  st.dataframe(df.head(10), width="stretch")

if st.button("Tampilkan Ringkasan Statistik"):
  st.dataframe(df.describe(), width="stretch")