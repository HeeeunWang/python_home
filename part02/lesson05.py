import streamlit as st
import common as c

st.title("CSV 업로드")
uploaded = st.file_uploader("매출 CSV", type= ["csv"])
if uploaded is None:
    st.info("data/sales.csv를 선택하세요.")
else:
    try:
        rows = c.parse_sales(uploaded.getvalue())
        print(type(rows).__name__)
        st.dataframe(rows)
        st.success(f'{len(rows)}행을 읽었습니다.',)
    except ValueError as exc:
        st.error(str(exc))