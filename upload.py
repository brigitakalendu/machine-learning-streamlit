import os
import pandas as pd
import streamlit as st

st.title("st.file_uploader - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

st.subheader("1. Unggah File CSV")
uploaded_files = st.file_uploader(
    "Pilih file CSV",
    type=["csv"],
    accept_multiple_files=True,
)
st.write("File yang diunggah:", uploaded_files)

if uploaded_files:
  for file_item in uploaded_files:
    st.markdown(f"**Pratinjau: {file_item.name}**")
    df_upload = pd.read_csv(file_item)
    st.dataframe(df_upload.head(10), width="stretch")
elif csv_path is not None:
  st.info(
      "Belum ada file baru yang diunggah; menampilkan pratinjau dataset"
      " B2B bawaan."
  )
  df_default = pd.read_csv(csv_path)
  st.dataframe(df_default.head(10), width="stretch")