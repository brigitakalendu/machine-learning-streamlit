import csv
import os
import time
import streamlit as st

st.set_page_config(page_title="Empty B2B", layout="wide")
st.title("st.empty - Wholesale Customer B2B")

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

status_slot = st.empty()
content_slot = st.empty()

with status_slot.container():
    st.info("Menyiapkan pratinjau dataset pelanggan B2B...")
    time.sleep(0.5)

status_slot.empty()

with content_slot.container():
    st.subheader("Data Pelanggan B2B (Via st.empty)")
    jumlah = st.slider("Jumlah baris ditampilkan:", 5, 25, 10, 5)
    st.write(f"Total baris dataset: **{len(rows)}** | Jumlah kolom: **{len(headers)}**")
    st.dataframe(rows[:jumlah], width="stretch")

if st.button("Kosongkan Konten"):
    content_slot.empty()
    st.success("Konten di dalam st.empty sudah dikosongkan.")
