from pathlib import Path
import streamlit as st
from common import parse_sales 

def summarize(rows):
    by_product = {}
    for row in rows:
        name = row["product"]
        by_product = by_product.get()


st.set_page_config(page_title="매출 대시보드", layout= "wide")
st.title("업로드 매출 대시보드")
uploaded = st.file_uploader("UTF-8 CSV", type=["csv"])
sample = Path(__file__).resolve().parents[1]/"data"/"sales.csv"
raw = uploaded.getvalue() if uploaded else sample.read_bytes()

try:
    rows = parse_sales(raw)
except ValueError as exc:
    st.error(str(exc))
    st.stop()

choices = ["전체"]+ sorted({row["product"] for row in rows})
selected = st.selectbox("상품", choices)
filtered = rows if selected == "전체" else [row for row in rows if row["product"]== selected]
# rows
# summary = 