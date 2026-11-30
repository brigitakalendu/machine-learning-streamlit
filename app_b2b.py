import os
import importlib.util
import numpy as np
import pandas as pd
import altair as alt
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Konfigurasi halaman utama (aman jika dipanggil dari script utama)
try:
    st.set_page_config(
        page_title="Aplikasi Analisis Wholesale Customer B2B",
        page_icon="📊",
        layout="wide",
    )
except st.StreamlitAPIException:
    pass

# --- 1. LOAD DATASET ---
base_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(base_dir)
nama_csv = "hasil_klasterisasi_wholesale_customer_b2b.csv"

candidates = [
    os.path.join(base_dir, nama_csv),
    os.path.join(parent_dir, nama_csv),
]
csv_path = next((p for p in candidates if os.path.exists(p)), None)

if csv_path is None:
    st.error(f"File '{nama_csv}' tidak ditemukan. Pastikan file berada di folder proyek.")
    st.stop()

df = pd.read_csv(csv_path)

produk_cols = [
    "Fresh",
    "Milk",
    "Grocery",
    "Frozen",
    "Detergents_Paper",
    "Delicassen",
]
if set(produk_cols).issubset(df.columns) and "Total_Belanja" not in df.columns:
    df["Total_Belanja"] = df[produk_cols].sum(axis=1)

# --- STYLING AGAR LEBIH MODERN ---
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 2.2rem;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #F8FAFC 0%, #EFF6FF 100%);
            border-right: 1px solid #E2E8F0;
        }

        .brand-box {
            background: linear-gradient(135deg, #0F172A 0%, #1D4ED8 100%);
            color: #FFFFFF;
            padding: 1rem 1.1rem;
            border-radius: 14px;
            margin-bottom: 1rem;
            box-shadow: 0 6px 16px rgba(29, 78, 216, 0.16);
        }

        .brand-box h3 {
            color: #FFFFFF !important;
            margin: 0 0 0.25rem 0 !important;
            padding: 0 !important;
            font-size: 1.1rem !important;
        }

        .brand-box p {
            color: #DBEAFE !important;
            margin: 0 !important;
            font-size: 0.82rem;
        }

        .menu-label {
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #475569;
            margin: 0.75rem 0 0.4rem 0;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] > label {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 10px;
            padding: 0.42rem 0.7rem;
            margin-bottom: 0.35rem;
            transition: all 0.15s ease;
        }

        [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
            border-color: #2563EB;
            background-color: #EFF6FF;
        }

        .hero-banner {
            background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #2563EB 100%);
            color: #FFFFFF;
            padding: 1.5rem 1.75rem;
            border-radius: 16px;
            margin-bottom: 1.25rem;
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.12);
        }

        .hero-banner h1 {
            color: #FFFFFF !important;
            margin: 0 0 0.3rem 0 !important;
            font-size: 1.7rem !important;
        }

        .hero-banner p {
            color: #E2E8F0 !important;
            margin: 0 !important;
            font-size: 0.95rem;
        }

        div[data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            padding: 0.9rem 1rem;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def jalankan_file_tambahan(rel_path: str):
    """Memuat dan menjalankan file .py tambahan (relatif terhadap folder proyek atau folder app_b2b.py)."""
    jalur_kandidat = [
        os.path.join(base_dir, rel_path),
        os.path.join(parent_dir, rel_path),
    ]
    target = next((p for p in jalur_kandidat if os.path.exists(p)), None)
    if not target:
        st.warning(f"File tambahan `{rel_path}` belum ditemukan.")
        return
    spec = importlib.util.spec_from_file_location("kode_tambahan_dinamis", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)


@st.cache_resource
def latih_model_kmeans(data_df: pd.DataFrame, cols: list[str], n_clusters: int = 4):
    """Melatih StandardScaler dan KMeans pada fitur produk yang tersedia."""
    bersih = data_df[cols].dropna()
    scaler = StandardScaler()
    scaled = scaler.fit_transform(bersih)
    model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = model.fit_predict(scaled)
    df_scaled = pd.DataFrame(scaled, columns=cols, index=bersih.index)
    return scaler, model, df_scaled, labels


# --- 2. SIDEBAR NAVIGASI & FILTER GLOBAL ---
with st.sidebar:
    st.markdown(
        """
        <div class="brand-box">
            <h3>📊 B2B Analytics Hub</h3>
            <p>Praktikum Wholesale Customer</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="menu-label">Navigasi Modul</div>', unsafe_allow_html=True)
    menu = st.sidebar.radio(
        "Pilih Modul Praktikum:",
        [
            "1. Beranda & Elemen Teks",
            "2. Data & Metrik B2B",
            "3. Visualisasi Grafik",
            "4. Input Form & Interaksi",
            "5. Media & Layout",
            "6. Control Flow (Filter Form)",
            "7. Metode",
            "8. Prediksi",
        ],
        label_visibility="collapsed",
    )

    st.markdown('<div class="menu-label">Filter Cepat Dataset</div>', unsafe_allow_html=True)
    with st.container(border=True):
        opsi_tipe = (
            ["Semua"] + sorted(df["Customer_Type"].dropna().unique().tolist())
            if "Customer_Type" in df.columns
            else ["Semua"]
        )
        filter_tipe = st.selectbox("Tipe Pelanggan:", opsi_tipe)

df_filtered = df if filter_tipe == "Semua" else df[df["Customer_Type"] == filter_tipe]

# --- 3. HEADER APLIKASI ---
st.markdown(
    f"""
    <div class="hero-banner">
        <h1>Aplikasi Analisis Data Wholesale Customer B2B</h1>
        <p>Dataset: <code>{nama_csv}</code> &bull; Filter aktif: <b>{filter_tipe}</b> ({len(df_filtered)} dari {len(df)} data)</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- 4. KONTEN PER MENU ---
if menu == "1. Beranda & Elemen Teks":
    st.header("Pengenalan & Elemen Teks Streamlit")
    st.markdown(
        "Aplikasi ini menggabungkan seluruh komponen praktikum **Bab 1 dan Bab 2** "
        "untuk mengeksplorasi dataset **:blue[Wholesale Customer B2B]**."
    )
    st.latex(
        r"\text{Total Belanja} = \text{Fresh} + \text{Milk} + \text{Grocery} + \text{Frozen} + \text{Detergents\_Paper} + \text{Delicassen}"
    )
    st.code(
        "df = pd.read_csv('hasil_klasterisasi_wholesale_customer_b2b.csv')\nst.dataframe(df.head())",
        language="python",
    )

elif menu == "2. Data & Metrik B2B":
    st.header("Tampilan Data, Metrik & JSON")
    c1, c2, c3 = st.columns(3)
    c1.metric("Jumlah Pelanggan", len(df_filtered))
    c2.metric("Jumlah Kolom", len(df_filtered.columns))
    if "Total_Belanja" in df_filtered.columns and len(df_filtered) > 0:
        c3.metric("Rata-Rata Total Belanja", f"{df_filtered['Total_Belanja'].mean():,.2f}")

    tab_df, tab_edit, tab_tbl, tab_json = st.tabs(
        ["DataFrame", "Data Editor", "Tabel Statis", "Format JSON"]
    )
    with tab_df:
        st.dataframe(df_filtered, use_container_width=True)
    with tab_edit:
        st.data_editor(df_filtered.head(10), num_rows="dynamic", use_container_width=True)
    with tab_tbl:
        st.table(df_filtered.head(5))
    with tab_json:
        st.json(df_filtered.head(2).to_dict(orient="records"))

elif menu == "3. Visualisasi Grafik":
    st.header("Visualisasi Grafik")
    tersedia_produk = [c for c in produk_cols if c in df_filtered.columns]

    if tersedia_produk and len(df_filtered) > 0:
        st.subheader("Line Chart & Area Chart (20 Data Pertama)")
        col_g1, col_g2 = st.columns(2)
        with col_g1:
            st.line_chart(df_filtered[tersedia_produk].head(20))
        with col_g2:
            st.area_chart(df_filtered[tersedia_produk].head(20))

    if {"Customer_Type", "Total_Belanja"}.issubset(df.columns):
        st.subheader("Rata-Rata Total Belanja per Tipe Pelanggan (Altair)")
        rata_df = df.groupby("Customer_Type", as_index=False)["Total_Belanja"].mean()
        chart = (
            alt.Chart(rata_df)
            .mark_bar()
            .encode(
                x=alt.X("Customer_Type:N", sort="-y", title="Tipe Pelanggan"),
                y=alt.Y("Total_Belanja:Q", title="Rata-Rata Total Belanja"),
                tooltip=["Customer_Type", "Total_Belanja"],
            )
            .interactive()
        )
        st.altair_chart(chart, use_container_width=True)

elif menu == "4. Input Form & Interaksi":
    st.header("Widget Input, Unduh & Pemilih Warna")
    if len(df_filtered) == 0:
        st.warning("Tidak ada data pada filter yang dipilih.")
        st.stop()

    jumlah_baris = st.slider(
        "Pilih jumlah baris pratinjau:",
        1,
        max(1, min(50, len(df_filtered))),
        min(10, max(1, len(df_filtered))),
    )
    kolom_pilih = st.multiselect(
        "Pilih kolom yang ditampilkan:",
        df_filtered.columns.tolist(),
        default=df_filtered.columns.tolist()[:5],
    )
    warna_chart = st.color_picker("Pilih warna grafik distribusi:", "#2563EB")

    if kolom_pilih:
        st.dataframe(df_filtered[kolom_pilih].head(jumlah_baris), use_container_width=True)

    if "Customer_Type" in df.columns:
        fig, ax = plt.subplots(figsize=(6, 3))
        df["Customer_Type"].value_counts().plot(
            kind="bar", ax=ax, color=warna_chart, edgecolor="black"
        )
        ax.set_title("Jumlah Pelanggan per Tipe")
        plt.xticks(rotation=20)
        plt.tight_layout()
        st.pyplot(fig)

    csv_bytes = df_filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Unduh Data Terfilter (CSV)",
        data=csv_bytes,
        file_name="data_b2b_terfilter.csv",
        mime="text/csv",
    )

elif menu == "5. Media & Layout":
    st.header("Komponen Media, Expander & Container")
    with st.container(border=True):
        st.subheader("Unggah Berkas CSV Tambahan")
        uploaded = st.file_uploader("Pilih file CSV baru:", type=["csv"])
        if uploaded is not None:
            st.dataframe(pd.read_csv(uploaded).head(5), use_container_width=True)

    with st.expander("Dokumentasi Kamera Pelanggan / Lapangan"):
        foto = st.camera_input("Ambil foto dokumentasi")
        if foto:
            st.image(foto, caption="Hasil tangkapan kamera")

elif menu == "6. Control Flow (Filter Form)":
    st.header("Pengaturan Alur dengan st.form & st.stop")
    with st.form("form_pencarian_b2b"):
        min_belanja = st.number_input(
            "Minimum Total Belanja:", min_value=0, value=20000, step=5000
        )
        batas_tampil = st.slider("Maksimal baris ditampilkan:", 5, 50, 15, 5)
        kirim = st.form_submit_button("Terapkan Filter")

    if not kirim:
        st.info("Atur kriteria di dalam form lalu klik **Terapkan Filter**.")
        st.stop()

    if "Total_Belanja" in df_filtered.columns:
        hasil_form = df_filtered[df_filtered["Total_Belanja"] >= min_belanja]
    else:
        hasil_form = df_filtered

    st.success(
        f"Ditemukan **{len(hasil_form)}** pelanggan dengan Total Belanja >= {min_belanja:,}."
    )
    st.dataframe(hasil_form.head(batas_tampil), use_container_width=True)

elif menu == "7. Metode":
    st.header("Metode Standardisasi & Klasterisasi K-Means")
    tersedia_produk = [c for c in produk_cols if c in df.columns]

    if not tersedia_produk:
        st.warning("Kolom produk utama tidak ditemukan pada dataset.")
    else:
        st.subheader("Statistik Deskriptif Fitur Belanja")
        st.dataframe(df[tersedia_produk].describe(), use_container_width=True)

        _, _, df_scaled, labels = latih_model_kmeans(df, tersedia_produk, n_clusters=4)
        st.subheader("Cuplikan Data Setelah Standardisasi (StandardScaler)")
        st.dataframe(df_scaled.head(5), use_container_width=True)

        df_cluster = df.loc[df_scaled.index].copy()
        kolom_kelompok = "Cluster" if "Cluster" in df_cluster.columns else "Cluster_KMeans"
        if kolom_kelompok not in df_cluster.columns:
            df_cluster[kolom_kelompok] = labels

        ringkasan = df_cluster.groupby(kolom_kelompok)[tersedia_produk].mean()
        ringkasan["Jumlah_Customer"] = df_cluster.groupby(kolom_kelompok).size()
        ringkasan["Total_Belanja_Rata2"] = ringkasan[tersedia_produk].sum(axis=1).round(2)

        st.subheader("Ringkasan per Cluster")
        st.dataframe(ringkasan, use_container_width=True)

elif menu == "8. Prediksi":
    st.header("Prediksi Cluster Pelanggan Baru")
    tersedia_produk = [c for c in produk_cols if c in df.columns]

    if not tersedia_produk:
        st.warning("Kolom produk utama tidak ditemukan pada dataset.")
    else:
        scaler, model, _, _ = latih_model_kmeans(df, tersedia_produk, n_clusters=4)

        with st.form("form_prediksi_cluster"):
            st.write("Masukkan estimasi nilai belanja pelanggan baru:")
            input_vals = {}
            kol_kiri, kol_kanan = st.columns(2)
            for idx, col_name in enumerate(tersedia_produk):
                target_col = kol_kiri if idx % 2 == 0 else kol_kanan
                default_val = int(df[col_name].median()) if len(df) > 0 else 1000
                input_vals[col_name] = target_col.number_input(
                    f"{col_name}:", min_value=0, value=default_val, step=500
                )
            prediksi_btn = st.form_submit_button("Prediksi Cluster")

        if prediksi_btn:
            input_df = pd.DataFrame([input_vals])
            input_scaled = scaler.transform(input_df[tersedia_produk])
            pred_cluster = int(model.predict(input_scaled)[0])
            total_input = sum(input_vals.values())

            st.success(f"Pelanggan baru diprediksi masuk ke **Cluster {pred_cluster}**.")
            st.metric("Total Estimasi Belanja", f"{total_input:,.0f}")