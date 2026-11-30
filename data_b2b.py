import os
import pandas as pd
import streamlit as st

st.title("Eksplorasi Data Wholesale Customer B2B")
st.caption("Dataset: hasil_klasterisasi_wholesale_customer_b2b.csv")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

if csv_path is None:
    st.error(
        "File 'hasil_klasterisasi_wholesale_customer_b2b.csv' tidak ditemukan di folder 'bab2' maupun 'machine learning(1)'."
    )
    st.stop()

df = pd.read_csv(csv_path)

st.subheader("1. Ringkasan Ukuran Data")
st.write("Jumlah baris dan kolom:", df.shape)
st.write("Nama kolom:", list(df.columns))

st.subheader("2. Tabel Data (st.dataframe)")
st.dataframe(df, use_container_width=True)

if {"Tipe_Pelanggan", "Total_Belanja"}.issubset(df.columns):
    st.subheader("3. Rata-Rata Total Belanja per Tipe Pelanggan B2B")
    rata_tipe = (
        df.groupby("Tipe_Pelanggan")["Total_Belanja"]
        .mean()
        .sort_values(ascending=False)
    )
    st.dataframe(rata_tipe.reset_index(name="Rata_Rata_Total_Belanja"))
    st.bar_chart(rata_tipe)
else:
    st.info(
        "Kolom 'Tipe_Pelanggan' atau 'Total_Belanja' belum terdeteksi otomatis. "
        "Kirimkan daftar nama kolom CSV jika ingin grafik dikelompokkan sesuai kolom aslinya."
    )