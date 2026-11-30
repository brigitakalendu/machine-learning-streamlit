import os
import pandas as pd
import streamlit as st

st.title("st.map - Wholesale Customer B2B")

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

st.subheader("1. Peta Titik Koordinat (st.map)")

# Deteksi otomatis jika dataset sudah memiliki kolom lat dan lon
lower_cols = {c.lower(): c for c in df.columns}
if "lat" in lower_cols and "lon" in lower_cols:
  map_df = df.rename(
      columns={lower_cols["lat"]: "lat", lower_cols["lon"]: "lon"}
  )[["lat", "lon"]].dropna()
  st.caption(
      "Menggunakan kolom koordinat ('lat' & 'lon') dari dataset B2B."
  )
else:
  # Data koordinat ilustrasi titik lokasi untuk keperluan demonstrasi st.map
  map_df = pd.DataFrame({
      "lokasi": [
          "Titik B2B 1 (BSD / Serpong)",
          "Titik B2B 2 (Pamulang)",
          "Titik B2B 3 (Ciputat)",
          "Titik B2B 4 (Bintaro)",
          "Titik B2B 5 (Alam Sutera)",
      ],
      "lat": [-6.3024, -6.3478, -6.3075, -6.2715, -6.2236],
      "lon": [106.6522, 106.7412, 106.7564, 106.7267, 106.6536],
  })
  st.info(
      "Dataset B2B tidak memiliki kolom 'lat' dan 'lon'; menampilkan titik"
      " koordinat ilustrasi untuk praktik st.map."
  )
  st.dataframe(map_df, width="stretch")

st.map(map_df[["lat", "lon"]])