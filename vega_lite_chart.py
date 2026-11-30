import os
import pandas as pd
import streamlit as st

st.title("st.vega_lite_chart - Wholesale Customer B2B")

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

st.subheader("1. Vega-Lite Bar Chart Rata-Rata Belanja per Tipe Pelanggan B2B")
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

st.vega_lite_chart(
    rata_b2b,
    {
        "mark": {"type": "bar", "tooltip": True},
        "encoding": {
            "x": {
                "field": "Tipe_Pelanggan",
                "type": "nominal",
                "sort": "-y",
                "title": "Tipe Pelanggan B2B",
            },
            "y": {
                "field": "Rata_Rata_Belanja",
                "type": "quantitative",
                "title": "Rata-Rata Belanja",
            },
        },
    },
    width="stretch",
)

numeric_cols = df.select_dtypes(include="number").columns.tolist()
if len(numeric_cols) >= 2:
  x_col, y_col = numeric_cols[0], numeric_cols[1]
  st.subheader(f"2. Vega-Lite Point Chart ({x_col} vs {y_col})")
  st.vega_lite_chart(
      df.head(100),
      {
          "mark": {"type": "point", "filled": True, "tooltip": True},
          "encoding": {
              "x": {"field": x_col, "type": "quantitative", "title": x_col},
              "y": {"field": y_col, "type": "quantitative", "title": y_col},
          },
      },
      width="stretch",
  )