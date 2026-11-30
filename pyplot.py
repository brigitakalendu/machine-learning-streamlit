import os
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.title("st.pyplot - Wholesale Customer B2B")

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

st.subheader("1. Matplotlib Bar Chart Rata-Rata Belanja per Tipe Pelanggan B2B")
tipe_pelanggan = [
    "Restoran",
    "Supermarket",
    "Kafe",
    "Distributor",
    "Toko Kelontong",
]
rata_belanja = [35162.03, 34994.14, 34943.96, 34046.57, 33805.67]

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(tipe_pelanggan, rata_belanja)
ax.set_title("Rata-Rata Total Belanja per Tipe Pelanggan B2B")
ax.set_xlabel("Tipe Pelanggan B2B")
ax.set_ylabel("Rata-Rata Belanja")
plt.xticks(rotation=15)
plt.tight_layout()
st.pyplot(fig)

numeric_cols = df.select_dtypes(include="number").columns.tolist()
if numeric_cols:
  col_target = numeric_cols[0]
  st.subheader(f"2. Histogram Kolom Numerik ({col_target})")
  fig_hist, ax_hist = plt.subplots(figsize=(8, 4))
  ax_hist.hist(df[col_target].dropna(), bins=15)
  ax_hist.set_title(f"Distribusi {col_target}")
  ax_hist.set_xlabel(col_target)
  ax_hist.set_ylabel("Frekuensi")
  plt.tight_layout()
  st.pyplot(fig_hist)