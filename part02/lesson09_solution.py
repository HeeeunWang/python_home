import streamlit as st

tab1, tab2 = st.tabs(["a", "b"])

with tab1:
    st.subheader("탭1")
with tab2:
    st.subheader("탭2")