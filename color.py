import os
import pandas as pd
import streamlit as st

st.title("st.color_picker - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

st.subheader("1. Pemilih Warna Heksadesimal")
warna = st.color_picker("Pilih warna penanda klaster B2B:", value="#00FFFF")
st.write("Ini adalah warna yang dipilih:", warna)

if csv_path is not None:
    st.subheader("2. Pratinjau Dataset B2B")
    df = pd.read_csv(csv_path)
    st.dataframe(df.head(5), width="stretch")