import csv
import os
import streamlit as st

st.set_page_config(page_title="Submit B2B", layout="wide")
st.title("st.form_submit_button - Wholesale Customer B2B")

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

with st.form("form_submit_b2b"):
    st.subheader("Pengaturan Submit Pratinjau")
    tipe_dipilih = st.selectbox(f"Filter {tipe_col or 'Tipe Pelanggan'}:", opsi_tipe)
    batas_baris = st.number_input(
        "Jumlah baris yang ingin ditampilkan:",
        min_value=1,
        max_value=max(1, len(rows)),
        value=min(10, max(1, len(rows))),
        step=1,
    )
    catatan_submit = st.text_input("Catatan / label submit (opsional):")
    tombol_submit = st.form_submit_button("Submit")

if tombol_submit:
    hasil = [r for r in rows if r.get(tipe_col) == tipe_dipilih] if (tipe_col and tipe_dipilih != "Semua") else rows

    st.success("Data berhasil di-submit!")
    if catatan_submit.strip():
        st.caption(f"Catatan: {catatan_submit.strip()}")
    st.write(f"Menampilkan **{min(int(batas_baris), len(hasil))}** dari **{len(hasil)}** baris data.")
    st.dataframe(hasil[:int(batas_baris)], width="stretch")
else:
    st.info("Isi parameter di atas lalu klik **Submit** untuk menampilkan hasil.")
