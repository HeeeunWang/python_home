import streamlit as st
st.title("과일 찹쌀떡 가게")

st.sidebar.header("찹쌀떡 종류")
st.sidebar.write("1. 스테디 셀러")
st.sidebar.write("2. 계절 한정")
st.sidebar.write("3. 콜라보")

left, right = st.columns(2)
with left:
    st.subheader("과일 찹쌀떡?")
    st.write("과일이 꽉 들어간 찹쌀떡이어요")
with right:
    st.subheader("구성 안내")
    st.write("2구")
    st.markdown("**딸기** *2")
    st.write("3구")
    st.markdown("**딸기**, 청포도, 제철과일")
    st.write("5구")
    st.markdown("**딸기** *2, 청포도, 제철과일 *2")