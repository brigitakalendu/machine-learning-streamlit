import csv
import os
import statistics
import streamlit as st

st.set_page_config(page_title="Sidebar B2B", layout="wide")
st.title("st.sidebar - Wholesale Customer B2B")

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

st.sidebar.header("Panel Kontrol Sidebar")
st.sidebar.write(f"Sumber data: `{os.path.basename(csv_path)}`")

tipe_col = next(
    (c for c in headers if any(k in c.lower() for k in ["tipe", "type", "cluster", "klaster"])),
    None,
)

if tipe_col:
    opsi = ["Semua"] + sorted({r[tipe_col] for r in rows if r.get(tipe_col)})
    pilihan = st.sidebar.selectbox(f"Filter {tipe_col}:", opsi)
    filtered_rows = rows if pilihan == "Semua" else [r for r in rows if r.get(tipe_col) == pilihan]
else:
    pilihan = "Semua"
    filtered_rows = rows

max_baris = max(1, len(rows))
default_baris = min(10, max_baris)
jumlah_baris = st.sidebar.slider("Jumlah baris pratinjau:", 1, max_baris, default_baris)
tampilkan_info = st.sidebar.checkbox("Tampilkan ringkasan kolom", value=True)

st.subheader("Pratinjau Dataset di Area Utama")
st.write(f"Filter aktif: **{pilihan}** | Baris cocok: **{len(filtered_rows)}** dari **{len(rows)}**")
st.dataframe(filtered_rows[:jumlah_baris], width="stretch")

if tampilkan_info:
    st.caption(f"Daftar kolom ({len(headers)}): {', '.join(headers)}")

numeric_cols = []
for h in headers:
    vals = []
    for r in filtered_rows:
        raw = (r.get(h) or "").strip()
        if raw:
            try:
                vals.append(float(raw))
            except ValueError:
                break
    if vals and len(vals) == len(filtered_rows):
        numeric_cols.append((h, vals))

if numeric_cols:
    col_utama, vals_utama = numeric_cols[0]
    st.metric(f"Rata-Rata {col_utama}", f"{statistics.mean(vals_utama):,.2f}")
