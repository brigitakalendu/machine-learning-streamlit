import os
import pandas as pd
import streamlit as st

st.title("st.date_input & st.time_input - Wholesale Customer B2B")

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

st.subheader("1. Input Tanggal & Waktu Evaluasi Data B2B")
tanggal_evaluasi = st.date_input("Pilih Tanggal Evaluasi Klaster B2B:")
st.write("Tanggal evaluasi yang dipilih:", tanggal_evaluasi)

waktu_evaluasi = st.time_input("Pilih Waktu Evaluasi Klaster B2B:")
st.write("Waktu evaluasi yang dipilih:", waktu_evaluasi)

st.subheader("2. Pratinjau Dataset B2B")
st.dataframe(df.head(5), width="stretch")