import streamlit as st

st.title('st.code')

kode_contoh = """
import pandas as pd
import streamlit as st

df = pd.read_csv('hasil_klasterisasi_wholesale_customer_b2b.csv')
st.dataframe(df.head())
"""

st.code(kode_contoh, language='python', line_numbers=True)