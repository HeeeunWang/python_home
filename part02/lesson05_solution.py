import streamlit as st
import common as c
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# resolve 상대경로를 절대경로로 바꿔주는것
# part2> parent0 / python_home> parent1
st.title("CSV 업로드")
uploaded = st.file_uploader("매출 CSV", type= ["csv"])
st.markdown("csv의 필수 열은 \"**product**\", \"**quantity**\", \"**price**\"입니다.")
if uploaded is None:
    st.subheader("Error Report")
    st.info("업로드에 실패하셨습니다.")
    st.info("data/sales.csv를 선택하세요.")
else:
    try:
        rows = c.parse_sales(uploaded.getvalue())
        if rows:
            st.subheader("CSV TABLE")
            st.write("CSV의 상위 3행을 표시합니다.")
            st.dataframe(rows[:3])
        st.success(f'{len(rows)}행을 읽었습니다.',)
    except ValueError as exc:
        st.subheader("Error Report")
        st.error(str(exc))