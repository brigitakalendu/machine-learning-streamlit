import os
import pandas as pd
import streamlit as st

st.title("st.json - Ringkasan Wholesale Customer B2B")

data_ringkasan = {
    "dataset": "hasil_klasterisasi_wholesale_customer_b2b.csv",
    "tipe_pelanggan_b2b": [
        {"tipe": "Restoran", "rata_rata_belanja": 35162.03},
        {"tipe": "Supermarket", "rata_rata_belanja": 34994.14},
        {"tipe": "Kafe", "rata_rata_belanja": 34943.96},
        {"tipe": "Distributor", "rata_rata_belanja": 34046.57},
        {"tipe": "Toko Kelontong", "rata_rata_belanja": 33805.67},
    ],
    "expanded_default": True,
}

st.subheader("1. Tampilan JSON dari Dictionary")
st.json(data_ringkasan, expanded=True)

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)
candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

if csv_path is not None:
  df = pd.read_csv(csv_path)
  st.subheader("2. Cuplikan Baris Pertama CSV dalam Format JSON")
  st.json(df.head(1).to_dict(orient="records"), expanded=False)