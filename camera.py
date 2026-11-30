import os
import pandas as pd
import streamlit as st

st.title("st.camera_input - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

st.subheader("1. Ambil Gambar dari Kamera")
picture = st.camera_input("Ambil Foto Dokumentasi / Pelanggan B2B")

if picture:
  st.image(picture, caption="Hasil tangkapan kamera")

if csv_path is not None:
  st.subheader("2. Pratinjau Dataset B2B")
  df = pd.read_csv(csv_path)
  st.dataframe(df.head(5), width="stretch")