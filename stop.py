import csv
import os
import streamlit as st

st.set_page_config(page_title="Stop B2B", layout="wide")
st.title("st.stop - Wholesale Customer B2B")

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

with open(csv_path, mode="r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    headers = reader.fieldnames or []

st.write(f"Total baris dataset: **{len(rows)}** | Jumlah kolom: **{len(headers)}**")

lanjut = st.checkbox("Tampilkan pratinjau data pelanggan B2B", value=False)
if not lanjut:
    st.warning("Eksekusi dihentikan sementara oleh st.stop() karena kotak centang belum aktif.")
    st.stop()

jumlah = st.slider("Jumlah baris ditampilkan:", 5, 25, 10, 5)
st.dataframe(rows[:jumlah], width="stretch")
st.success("Bagian setelah st.stop() berhasil dijalankan.")
