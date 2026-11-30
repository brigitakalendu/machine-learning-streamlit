import streamlit as st

st.title('st.latex')
st.latex(r'\sqrt{x^2 + y^2} = 1')
st.latex(r'''
    a + ar + ar^2 + ar^3 + \cdots + ar^{n-1} =
    \sum_{k=0}^{n-1} ar^k =
    a \left(\frac{1-r^{n}}{1-r}\right)
''')