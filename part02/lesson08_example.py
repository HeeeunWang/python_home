import streamlit as st

st.title("F&Q 도우미")
# 키워드 등록
answers= {"환불": "반품 신청은 수령 후 7일 이내입니다.",
          "배송": "배송 준비는 영업일 기준 2일입니다."}
# 채팅창 초기화
if "chat" not in st.session_state:
    st.session_state.chat= []
# 질문 입력
question = st.chat_input("궁금한 점을 입력하세요")
if question and question.strip():
    reply= "등록된 답변이 없습니다." # 답변 초기 설정
    for keyword, answer in answers.items():
        if keyword in question:
            reply= answer # 키워드가 존재할 경우 지정 키워드의 답변으로 설정
    # 질문과 답변 기록
    st.session_state.chat.append({"role": "user", "content": question})
    st.session_state.chat.append({"role": "assistant", "content": reply})
# 표출
for message in st.session_state.chat:
    with st.chat_message(message["role"]):
        st.write(message["content"])