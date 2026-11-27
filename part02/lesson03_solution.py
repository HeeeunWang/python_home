import streamlit as st

st.title("구매 금액 예상")
price= st.number_input("단가", min_value=0, value = 3000)
quantity = st.number_input("수량", min_value=0, max_value=20, value = 1)

if st.button("계산"):
    st.metric("총액", f"{price*quantity:,}원")