import os
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("st.image - Wholesale Customer B2B")

base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)

candidates = [
    os.path.join(base_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
    os.path.join(parent_dir, "hasil_klasterisasi_wholesale_customer_b2b.csv"),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

img_path = os.path.join(base_dir, "banner_klaster_b2b.png")

if csv_path is not None:
    df = pd.read_csv(csv_path)
    if "Customer_Type" in df.columns:
        counts = df["Customer_Type"].value_counts()
        fig, ax = plt.subplots(figsize=(6, 3))
        counts.plot(kind="bar", ax=ax, color="#00FFFF", edgecolor="black")
        ax.set_title("Distribusi Tipe Pelanggan B2B")
        ax.set_ylabel("Jumlah")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        fig.savefig(img_path, dpi=150)
        plt.close(fig)

if os.path.exists(img_path):
    st.image(img_path, caption="Visualisasi Distribusi Tipe Pelanggan B2B", use_container_width=True)
else:
    st.info("Gambar banner B2B belum tersedia.")