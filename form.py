import csv
import os
import streamlit as st

st.set_page_config(page_title="Form B2B", layout="wide")
st.title("st.form - Wholesale Customer B2B")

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

tipe_col = next(
    (c for c in headers if any(k in c.lower() for k in ["tipe", "type", "cluster", "klaster"])),
    None,
)

opsi_tipe = ["Semua"] + sorted({r[tipe_col] for r in rows if r.get(tipe_col)}) if tipe_col else ["Semua"]

with st.form("form_filter_b2b"):
    st.subheader("Form Filter Pratinjau Dataset")
    pilihan_tipe = st.selectbox(f"Pilih {tipe_col or 'Tipe Pelanggan'}:", opsi_tipe)
    jumlah_baris = st.slider("Jumlah baris ditampilkan:", 5, 30, 10, 5)
    submitted = st.form_submit_button("Terapkan Filter")

if submitted:
    if tipe_col and pilihan_tipe != "Semua":
        hasil = [r for r in rows if r.get(tipe_col) == pilihan_tipe]
    else:
        hasil = rows

    st.success(f"Filter diterapkan — Menampilkan **{min(jumlah_baris, len(hasil))}** dari **{len(hasil)}** baris.")
    st.dataframe(hasil[:jumlah_baris], width="stretch")
else:
    st.info("Atur filter di dalam form lalu klik **Terapkan Filter** untuk memperbarui pratinjau data.")
