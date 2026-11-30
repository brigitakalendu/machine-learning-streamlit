import os
import pandas as pd
import streamlit as st

st.title("st.data_editor - Wholesale Customer B2B")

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

st.subheader("1. Editor Data Interaktif Dataset B2B")
st.caption(
    "Di modul menggunakan st.experimental_data_editor()[cite: 52]; pada"
    " Streamlit terbaru gunakan st.data_editor()."
)

cuplikan_df = df.head(10).copy()
edited_df = st.data_editor(
    cuplikan_df,
    num_rows="dynamic",
    width="stretch",
)

st.subheader("2. Hasil Data Setelah Diedit")
st.dataframe(edited_df, width="stretch")