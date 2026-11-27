import streamlit as st

st.subheader("점수올려 점수내려")
if "score" not in st.session_state:
    st.session_state.score = 0
if st.button("올려"):
    st.session_state.score += 10
if st.button("내려"):
    if st.session_state.score - 5 < 0:
        st.error("0 아래로는 못내림")
    else:
        st.session_state.score -= 5
st.metric("점수는?", st.session_state.score)