import os
import numpy as np
import pandas as pd
import streamlit as st


def _muat_dataset_fallback(nama_csv: str = "hasil_klasterisasi_wholesale_customer_b2b.csv") -> pd.DataFrame:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(base_dir)
    kandidat = [
        os.path.join(base_dir, nama_csv),
        os.path.join(parent_dir, nama_csv),
        os.path.join(base_dir, "bab2", nama_csv),
    ]
    path = next((p for p in kandidat if os.path.exists(p)), None)
    if path is None:
        st.error(f"Dataset '{nama_csv}' tidak ditemukan.")
        st.stop()
    df_lokal = pd.read_csv(path)
    if "Total_Belanja" not in df_lokal.columns:
        produk_cols = ["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]
        tersedia = [c for c in produk_cols if c in df_lokal.columns]
        if tersedia:
            df_lokal["Total_Belanja"] = df_lokal[tersedia].sum(axis=1)
    return df_lokal


def render_prediksi(df: pd.DataFrame | None = None) -> None:
    """Merender halaman prediksi B2B di dalam aplikasi utama atau mode mandiri."""
    if df is None:
        df = _muat_dataset_fallback()

    st.header("Prediksi Belanja Pelanggan B2B")

    fitur_produk = [
        c
        for c in ["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]
        if c in df.columns and "Total_Belanja" in df.columns
    ]

    if not fitur_produk:
        st.warning("Kolom kategori produk atau `Total_Belanja` belum tersedia di dataset.")
        return

    st.caption(
        "Atur nilai belanja per kategori produk di bawah ini untuk memprediksi estimasi `Total_Belanja`."
    )

    with st.form("form_prediksi_khusus_b2b"):
        col_kiri, col_kanan = st.columns(2)
        input_user: dict[str, float] = {}

        for idx, nama_kolom in enumerate(fitur_produk):
            kolom_target = col_kiri if idx % 2 == 0 else col_kanan
            nilai_tengah = float(df[nama_kolom].median())
            batas_atas = float(max(df[nama_kolom].max(), nilai_tengah * 2, 1000.0))
            input_user[nama_kolom] = kolom_target.number_input(
                f"{nama_kolom} (Median: {nilai_tengah:,.0f})",
                min_value=0.0,
                max_value=batas_atas,
                value=round(nilai_tengah, 2),
                step=500.0,
            )

        tombol_prediksi = st.form_submit_button("Prediksi Sekarang")

    X_train = df[fitur_produk].fillna(0)
    y_train = df["Total_Belanja"].fillna(0)
    X_baru = pd.DataFrame([input_user])[fitur_produk]

    try:
        from sklearn.ensemble import RandomForestRegressor

        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        prediksi_nilai = float(model.predict(X_baru)[0])
        nama_metode = "Random Forest Regressor"
    except ImportError:
        prediksi_nilai = float(X_baru.sum(axis=1).iloc[0])
        nama_metode = "Akumulasi Kategori Produk"

    rata_total = float(y_train.mean())
    selisih_persen = ((prediksi_nilai - rata_total) / rata_total * 100) if rata_total else 0.0

    m1, m2, m3 = st.columns(3)
    m1.metric("Estimasi Total Belanja", f"{prediksi_nilai:,.2f}")
    m2.metric("Rata-Rata Dataset", f"{rata_total:,.2f}")
    m3.metric("Perbandingan Rata-Rata", f"{selisih_persen:+.1f}%")

    if tombol_prediksi:
        st.success(f"Prediksi berhasil dihitung menggunakan **{nama_metode}**.")
    else:
        st.caption(f"Metode aktif: **{nama_metode}** • Ubah nilai lalu klik **Prediksi Sekarang**.")


if __name__ == "__main__":
    st.set_page_config(page_title="Prediksi B2B", page_icon="🔮", layout="wide")
    render_prediksi()