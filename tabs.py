import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Tabs B2B", layout="wide")
st.title("st.tabs - Wholesale Customer B2B")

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

tab1, tab2, tab3 = st.tabs(["Tabel Data", "Statistik Deskriptif", "Distribusi Tipe"])

with tab1:
    st.subheader("Pratinjau Data Pelanggan B2B")
    st.dataframe(df.head(15), width="stretch")

with tab2:
    st.subheader("Ringkasan Statistik Kolom Numerik")
    st.dataframe(df.describe(), width="stretch")

with tab3:
    st.subheader("Jumlah Data per Tipe Pelanggan")
    if "Customer_Type" in df.columns:
        st.bar_chart(df["Customer_Type"].value_counts(), width="stretch")
    else:
        st.info("Kolom Customer_Type tidak tersedia.")