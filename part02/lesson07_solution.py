import streamlit as st

st.title("참가인원 신청 미리보기")
if "check_list" not in st.session_state:
    st.session_state.check_list = []
with st.form("order_form"):
    name = st.text_input("이름")
    email= st.text_input("이메일")
    submitted = st.form_submit_button("제출하기")
if submitted:
    if not "@" in email: 
        # re.fullmatch(정규표현식, email) <명확한 양식 판단 가능
        st.error("이메일 형식이 잘못되었습니다.") 
    elif len(st.session_state.check_list) >= 10:
        st.error("모집종료되었습니다.")
    else:
        user = {"name": name.strip(),
                "email": email.strip()}
        st.session_state.check_list.append(user)
if st.session_state.check_list:
    for number, user in enumerate(st.session_state.check_list):
        st.write(f'{number+1}. name ({user["name"]}) email ({user["email"]})')