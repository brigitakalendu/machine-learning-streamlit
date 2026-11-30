import os
import csv
import streamlit as st

st.set_page_config(page_title="Expander B2B", layout="wide")
st.title("st.expander - Wholesale Customer B2B")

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

st.write("Total baris data:", len(rows))

with st.expander("Lihat Pratinjau 10 Baris Pertama", expanded=True):
    st.dataframe(rows[:10], width="stretch")

with st.expander("Lihat Informasi Kolom Dataset"):
    st.write("Daftar kolom:", headers)
    st.write("Jumlah kolom:", len(headers))

with st.expander("Lihat Catatan Klasterisasi B2B"):
    st.info("Panel expander membantu menyembunyikan atau menampilkan detail tambahan agar halaman tetap ringkas.")