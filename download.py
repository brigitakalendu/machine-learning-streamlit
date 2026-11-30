import os
import pandas as pd
import streamlit as st

st.title("st.download_button - Wholesale Customer B2B")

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


@st.cache_data
def convert_df_to_csv(dataframe):
  return dataframe.to_csv(index=False).encode("utf-8")


st.subheader("1. Pratinjau & Unduh Dataset B2B")
st.dataframe(df.head(10), width="stretch")

csv_bytes = convert_df_to_csv(df)
st.download_button(
    label="Download Data Wholesale Customer B2B (CSV)",
    data=csv_bytes,
    file_name="hasil_klasterisasi_wholesale_customer_b2b.csv",
    mime="text/csv",
)