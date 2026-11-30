import os
import pandas as pd
import streamlit as st

st.title("st.multiselect - Wholesale Customer B2B")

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

st.subheader("1. Pilihan Ganda Tipe Pelanggan B2B")
tipe_terpilih = st.multiselect(
    "Pilih Tipe Pelanggan B2B:",
    ["Restoran", "Supermarket", "Kafe", "Distributor", "Toko Kelontong"],
    default=["Restoran", "Supermarket"],
)
st.write("Tipe pelanggan yang dipilih:", tipe_terpilih)

st.subheader("2. Pilihan Ganda Kolom Dataset B2B")
semua_kolom = df.columns.tolist()
kolom_terpilih = st.multiselect(
    "Pilih kolom yang ingin ditampilkan:",
    options=semua_kolom,
    default=semua_kolom[: min(4, len(semua_kolom))],
)
if kolom_terpilih:
  st.dataframe(df[kolom_terpilih].head(10), width="stretch")
else:
  st.warning("Pilih minimal satu kolom untuk menampilkan tabel.")