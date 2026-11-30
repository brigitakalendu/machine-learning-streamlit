import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Columns B2B", layout="wide")
st.title("st.columns - Wholesale Customer B2B")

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

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Jumlah Data", len(df))
with col2:
    st.metric("Jumlah Kolom", len(df.columns))
with col3:
    if "Customer_Type" in df.columns:
        st.metric("Jumlah Tipe Pelanggan", df["Customer_Type"].nunique())
    else:
        st.metric("Kolom Numerik", len(df.select_dtypes(include="number").columns))

kiri, kanan = st.columns([2, 1])

with kiri:
    st.subheader("Pratinjau Data B2B")
    st.dataframe(df.head(10), width="stretch")

with kanan:
    st.subheader("Distribusi Tipe Pelanggan")
    if "Customer_Type" in df.columns:
        st.bar_chart(df["Customer_Type"].value_counts(), width="stretch")
    else:
        st.info("Kolom Customer_Type tidak tersedia.")