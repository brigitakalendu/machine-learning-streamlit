import csv
import os
import statistics
import streamlit as st

st.set_page_config(page_title="Container B2B", layout="wide")
st.title("st.container - Wholesale Customer B2B")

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

ringkasan_box = st.container(border=True)
with ringkasan_box:
    st.subheader("1. Ringkasan Dataset B2B")
    col1, col2 = st.columns(2)
    col1.metric("Total Baris", len(rows))
    col2.metric("Total Kolom", len(headers))

data_box = st.container(border=True)
with data_box:
    st.subheader("2. Pratinjau Data & Statistik Awal")
    jumlah = st.slider("Jumlah baris ditampilkan:", 5, 25, 10, 5)
    st.dataframe(rows[:jumlah], width="stretch")

    numeric_col = None
    numeric_vals = []
    for h in headers:
        vals = []
        for r in rows:
            raw = (r.get(h) or "").strip()
            if raw:
                try:
                    vals.append(float(raw))
                except ValueError:
                    break
        if vals and len(vals) == len(rows):
            numeric_col = h
            numeric_vals = vals
            break

    if numeric_col:
        st.write(
            f"Kolom numerik **{numeric_col}** — Rata-rata: **{statistics.mean(numeric_vals):,.2f}**, "
            f"Median: **{statistics.median(numeric_vals):,.2f}**"
        )