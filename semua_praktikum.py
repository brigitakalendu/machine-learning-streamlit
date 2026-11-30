import streamlit as st
import importlib.util
from pathlib import Path

st.set_page_config(
    page_title="Data Mining Web App",
    page_icon="🌐",
    layout="wide",
)

BASE_DIR = Path(__file__).parent

# Daftar fitur / modul di panel kiri (ganti label sesuka kamu agar terasa seperti menu aplikasi)
MENU_BAB1 = {
    "Pengenalan Web Mining": "bab1/main.py",
}

MENU_BAB2 = {
    "Altair Chart": "bab2/altair_chart.py",
    "App B2B": "bab2/app_b2b.py",
    "Area Chart": "bab2/area_chart.py",
    "Audio": "bab2/audio.py",
    "Bar Chart": "bab2/bar_chart.py",
    "Button": "bab2/button.py",
    "Camera": "bab2/camera.py",
    "Caption": "bab2/caption.py",
    "Checkbox": "bab2/checkbox.py",
    "Code": "bab2/code.py",
    "Color": "bab2/color.py",
    "Columns": "bab2/columns.py",
    "Container": "bab2/container.py",
    "Data B2B": "bab2/data_b2b.py",
    "Data Editor": "bab2/dataeditor.py",
    "Date": "bab2/date.py",
}

# Slot untuk 2 kode tambahan yang akan kita masukkan sebentar lagi
MENU_TAMBAHAN = {
    # "Fitur Tambahan 1": "path/kode_tambahan_1.py",
    # "Fitur Tambahan 2": "path/kode_tambahan_2.py",
}

# CSS ringan agar tampilan lebih seperti aplikasi web
st.markdown(
    """
    <style>
        .app-banner {
            background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%);
            color: white;
            padding: 1.5rem 1.8rem;
            border-radius: 14px;
            margin-bottom: 1.2rem;
        }
        .app-banner h1 {
            color: white;
            margin: 0 0 0.4rem 0;
            font-size: 1.8rem;
        }
        .app-banner p {
            margin: 0;
            opacity: 0.92;
            font-size: 0.98rem;
        }
        .info-card {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 1.1rem 1.2rem;
            margin-bottom: 0.8rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def jalankan_modul(relative_path: str):
    file_path = BASE_DIR / relative_path
    if not file_path.exists():
        st.warning(f"File `{relative_path}` belum ditemukan di folder proyek.")
        return

    spec = importlib.util.spec_from_file_location("modul_praktikum", file_path)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)


# --- PANEL KIRI (MENU APLIKASI) ---
with st.sidebar:
    st.markdown("## 🌐 Web Mining App")
    st.caption("Portal Praktikum & Eksperimen")
    st.divider()

    halaman = st.radio(
        "Menu Utama",
        [
            "🏠 Beranda",
            "📘 Modul Bab 1",
            "📊 Modul Bab 2",
            "✨ 2 Kode Tambahan",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    modul_dipilih = None
    if halaman == "📘 Modul Bab 1":
        st.caption("Pilih Fitur Bab 1")
        nama_fitur = st.selectbox("Fitur Bab 1", list(MENU_BAB1.keys()), label_visibility="collapsed")
        modul_dipilih = MENU_BAB1[nama_fitur]

    elif halaman == "📊 Modul Bab 2":
        st.caption("Pilih Komponen / Grafik")
        nama_fitur = st.selectbox("Komponen Bab 2", list(MENU_BAB2.keys()), label_visibility="collapsed")
        modul_dipilih = MENU_BAB2[nama_fitur]

    elif halaman == "✨ 2 Kode Tambahan":
        st.caption("Fitur Baru (2 Modul)")
        if MENU_TAMBAHAN:
            nama_fitur = st.selectbox("Kode Tambahan", list(MENU_TAMBAHAN.keys()), label_visibility="collapsed")
            modul_dipilih = MENU_TAMBAHAN[nama_fitur]
        else:
            st.info("Belum ada kode tambahan yang dimasukkan.")


# --- HALAMAN UTAMA ---
if halaman == "🏠 Beranda":
    st.markdown(
        """
        <div class="app-banner">
            <h1>Aplikasi Web Data Mining</h1>
            <p>Antarmuka terpadu untuk menjalankan modul praktikum, visualisasi data, dan fitur tambahan.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Modul Bab 1", f"{len(MENU_BAB1)} Fitur")
    c2.metric("Modul Bab 2", f"{len(MENU_BAB2)} Komponen")
    c3.metric("Kode Tambahan", f"{len(MENU_TAMBAHAN)} / 2 Terpasang")

    st.markdown("### Ringkasan Menu Aplikasi")
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(
            """
            <div class="info-card">
                <h4>🏠 Beranda & 📘 Modul Bab 1</h4>
                <p>Halaman pembuka aplikasi serta demonstrasi awal aplikasi web data mining.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown(
            """
            <div class="info-card">
                <h4>📊 Modul Bab 2 & ✨ 2 Kode Tambahan</h4>
                <p>Eksplorasi komponen UI, grafik, dan slot siap pakai untuk 2 kode baru yang akan ditambahkan.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

elif modul_dipilih:
    st.subheader(nama_fitur)
    st.caption(f"Sumber modul: `{modul_dipilih}`")
    st.divider()
    jalankan_modul(modul_dipilih)

else:
    st.subheader("2 Kode Tambahan")
    st.info(
        "Bagian ini sudah disiapkan untuk **2 kode tambahan**. "
        "Kirimkan saja 2 kode tersebut beserta nama menunya kalau sudah siap kita pasang."
    )