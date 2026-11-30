import pandas as pd
import streamlit as st

st.write(1234)
st.write(
    pd.DataFrame({
        'first column': [1, 2, 3, 4],
        'second column': [10, 20, 30, 40],
    })
)