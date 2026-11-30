import os
import pandas as pd
import streamlit as st

st.title("st.text_input, st.number_input & st.text_area - B2B")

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

st.subheader("1. Input Teks, Angka & Text Area")
nama_pelanggan = st.text_input("Nama / Tipe Pelanggan B2B:", "")
st.write("Nama / tipe yang diinputkan:", nama_pelanggan)

maks_baris = max(1, len(df))
jumlah_baris = st.number_input(
    "Pilih jumlah baris data B2B yang ditampilkan:",
    min_value=1,
    max_value=maks_baris,
    value=min(5, maks_baris),
    step=1,
)
st.write("Jumlah baris yang dipilih:", jumlah_baris)

catatan_analisis = st.text_area(
    "Catatan / Alamat / Keterangan Klaster:",
    "",
)
st.write("Inputan Textarea:", catatan_analisis)

st.subheader("2. Pratinjau Data Sesuai Jumlah Baris")
st.dataframe(df.head(int(jumlah_baris)), width="stretch")