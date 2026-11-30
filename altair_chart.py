import os
import altair as alt
import pandas as pd
import streamlit as st

st.title("Wholesale Customer B2B")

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

df = pd.read_csv(csv_path)

st.subheader("1. Altair Bar Chart Rata-Rata Belanja per Tipe Pelanggan B2B")
rata_b2b = pd.DataFrame({
    "Tipe_Pelanggan": [
        "Restoran",
        "Supermarket",
        "Kafe",
        "Distributor",
        "Toko Kelontong",
    ],
    "Rata_Rata_Belanja": [35162.03, 34994.14, 34943.96, 34046.57, 33805.67],
})

chart_bar = (
    alt.Chart(rata_b2b)
    .mark_bar()
    .encode(
        x=alt.X("Tipe_Pelanggan:N", sort="-y", title="Tipe Pelanggan B2B"),
        y=alt.Y("Rata_Rata_Belanja:Q", title="Rata-Rata Belanja"),
        tooltip=["Tipe_Pelanggan", "Rata_Rata_Belanja"],
    )
    .interactive()
)
st.altair_chart(chart_bar, use_container_width=True)

numeric_cols = df.select_dtypes(include="number").columns.tolist()
if len(numeric_cols) >= 2:
  x_col, y_col = numeric_cols[0], numeric_cols[1]
  st.subheader(f"2. Altair Scatter Chart ({x_col} vs {y_col})")
  chart_scatter = (
      alt.Chart(df.head(100))
      .mark_circle(size=60)
      .encode(
          x=alt.X(f"{x_col}:Q", title=x_col),
          y=alt.Y(f"{y_col}:Q", title=y_col),
          tooltip=numeric_cols[:4],
      )
      .interactive()
  )
  st.altair_chart(chart_scatter, use_container_width=True)