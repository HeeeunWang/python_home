import pandas as pd
import streamlit as st
st.title("상품별 매출")
rows = [
    {"product": "pen", "quantity": 20, "price": 1500},
    {"product": "book", "quantity": 2, "price": 12000}
]
df = pd.DataFrame(rows)
df["revenue"]= df["quantity"] * df["price"]

st.dataframe(df, hide_index=False) # streamlit이 dict를 못받음
st.bar_chart(df.set_index("product")["revenue"], width=300)
st.metric("총매출", f"{int(df["revenue"].sum())}")