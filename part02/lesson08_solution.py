import streamlit as st
if "messages" not in st.session_state:
    st.session_state.messages = []

question = st.chat_input("질문!")
if question and question.strip():
    st.session_state.messages.append(
        [{"role": "user", "content": question}, 
         {"role": "assistant", "content": f"길이: {len(question)}"}]
    )  
    st.session_state.messages = st.session_state.messages[-10:]
