from pathlib import Path
import streamlit as st
import pandas as pd
from common import parse_sales, summarize
from datetime import date, datetime, timedelta

# 기본 환경
st.set_page_config(page_title="가계부 및 월간 지출 분석", layout= "wide")
st.title("🌆오늘의 가계부")
st.markdown("**얼마나 쓰셨나요?**")
# session_state 초기화
if "account_books" not in st.session_state:
    st.session_state.account_books = []
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "안녕하세요! 오늘도 많이 쓰셨나요?"}
    ]
if "selected_date" not in st.session_state:
    st.session_state.selected_date = date.today()
# 세팅값: 별도 클래스로 빼두면 좋긴함
expense_category = ["식비", "교통비", "주거", "쇼핑", "여가/취미", "카페", "의료/건강", "통신", "기타"]
income_category = ["급여", "용돈", "기타"]
payment_method_choices = ["카드", "현금", "계좌이체", "기타"]
selected_columns = ["trans_date", 
                    "trans_type", 
                    "category", 
                    "amount", 
                    "description", 
                    "payment_method", 
                    "memo"]
column_config={
        "trans_date": "거래 날짜",
        "trans_type": "거래 유형",
        "category": "카테고리",
        "amount": "금액",
        "description": "거래 내용",
        "payment_method": "결제 수단",
        "memo": "메모"
    }
# 캐싱 적용 함수 정의
@st.cache_data(ttl=60)
def get_cached_summary(rows):
    return summarize(rows)

# 사이드바
st.sidebar.header("⚙️ 가계부 주인")
uploaded = st.sidebar.file_uploader("UTF-8 CSV", type= ["csv"])

if st.sidebar.button("캐시 삭제"):
    get_cached_summary.clear()
    st.sidebar.success("캐시 내역을 지웠습니다.")

if st.sidebar.button("가계부 입력 내역 초기화"):
    st.session_state.account_books=[]
    st.sidebar.warning("작성한 가계부 내역이 초기화되었습니다.")

if uploaded:
    try:
        base_rows = parse_sales(uploaded.getvalue())
        st.sidebar.success(f"CSV에서 {len(base_rows)}행을 불러왔습니다.")
    except ValueError as exc:
        st.sidebar.error(str(exc))
else:
    try:
        # 샘플 패스의 이름 heeeun도 입력받아서 바꿀 수 있으면 좋겠슨
        sample_path = Path(__file__).resolve().parents[1]/"data"/"heeeun_account_books.csv"
        base_rows = parse_sales(sample_path.read_bytes())
    except:
        base_rows = []

all_rows = base_rows + st.session_state.account_books

# 저장버튼이있으면좋겠슨?
if st.sidebar.button("가계부 입력 내역 저장"):
    st.rerun()

# 메인 tab1
tab1, tab2, tab3 = st.tabs(["가계부 기록하기", "가계부 모아보기", "가계부 분석하기"])

with tab1:
    st.subheader("가계부 등록")
    # trans_type
    trans_type = st.segmented_control(
                    "거래 유형 *",
                    options=["지출", "수입"],
                    default="지출",
                    selection_mode="single"
                )
    with st.form("tab1_form", clear_on_submit=True):
        # id = int(all_rows[-1]["id"]) + 1
        print(all_rows)
        # 기존 데이터가 있으면 이어서 없으면 id = 1부터 시작
        # id
        if all_rows:
            id = max(int(row["id"]) for row in all_rows) +1
        else:
            id = 1
        # trans_date
        c1, c2 = st.columns(2)
        trans_date = c1.date_input(
            "거래 날짜 *",
            value=date.today()
        )
        trans_time = c2.time_input(
            "거래 시간 *",
            value=datetime.now().time().replace(second=0, microsecond=0)
        )
        trans_datetime = datetime.combine(
            trans_date,
            trans_time
        )
        # category
        if trans_type == "지출":
            category = st.selectbox("카테고리 *", expense_category)
        else:
            category = st.selectbox("카테고리 *", income_category)
        
        # amount, description
        c3, c4 = st.columns(2)
        amount = c3.number_input("금액 *", min_value=1, value=10000, step=1000)
        description = c4.text_input("거래 내용", max_chars=20, placeholder="최대 20자까지 입력 가능") 
        # payment_method, memo
        c5, c6 = st.columns(2)
        payment_method = c5.selectbox("결제 수단 *", payment_method_choices)
        memo = c6.text_input("메모", max_chars=40, placeholder="최대 40자까지 입력 가능")  
        submitted = st.form_submit_button("가계부 등록")      
    # 필수 제출 데이터 검증
    if submitted:
        errors = []
        if not trans_type:
            errors.append("거래 유형을 선택해주세요.")
        if not trans_datetime:
            errors.append("거래 날짜를 선택해주세요.")
        if not category:
            errors.append("카테고리를 선택해주세요.")
        if amount <= 0:
            errors.append("금액을 입력해주세요.")
        # if not description.strip():
        #     errors.append("거래 내용을 입력해주세요.")
        if not payment_method:
            errors.append("결제 수단을 선택해주세요.")
        # if amount < 0 :
        account_book = {
            'id': id, # 필수
            'trans_date': trans_datetime, # 필수
            'trans_type': trans_type, # 필수
            'category': category, # 필수
            'amount': amount, # 필수
            'description': description.strip(),
            'payment_method': payment_method, # 필수
            'memo': memo.strip()
        }
        if errors:
            for error in errors:
                st.error(error)
        else:
            st.session_state.account_books.append(account_book)
            st.success("가계부 등록 완료")
with tab2:
    st.subheader("가계부 조회")
    all_rows_df = pd.DataFrame(all_rows)
    # 조회 날짜 지정
    c1, c2, c3 = st.columns([1, 5, 1])
    with c1:
        if st.button("<전날", use_container_width=True):
            st.session_state.selected_date -= timedelta(days=1)
            # st.rerun()
    with c3:
        if st.button("다음날>", use_container_width=True):
            st.session_state.selected_date += timedelta(days=1)
            # st.rerun()
    # 검색 조건
    selected_trans_type = st.segmented_control(
                                "거래 유형 *",
                                options=["지출", "수입"],
                                default=["지출", "수입"],
                                selection_mode="multi",
                                label_visibility="collapsed"
                            )
    with st.form("tab2_form"): # , clear_on_submit=True
        selected_expense_category = st.pills("지출 카테고리", expense_category, selection_mode="multi", disabled="지출" not in selected_trans_type)
        selected_payment_method = st.pills("결제 수단", payment_method_choices, disabled="지출" not in selected_trans_type)
        selected_income_category = st.pills("수입 카테고리", income_category, disabled="수입" not in selected_trans_type)
        submitted = st.form_submit_button("검색")  

    searched_df = pd.DataFrame(all_rows)
    if submitted:
        # 필터링
        필터링다시하기
        if selected_trans_type:
            searched_df = searched_df[searched_df["trans_type"].isin(selected_trans_type)]
        if selected_expense_category:
            searched_df = searched_df[searched_df["category"].isin(selected_expense_category)]
        if selected_payment_method:
            searched_df = searched_df[searched_df["payment_method"].isin(selected_payment_method)]
        if selected_income_category:
            searched_df = searched_df[searched_df["category"].isin(selected_income_category)]

    # 날짜 선택
    selected_date = c2.date_input("조회 날짜", value=st.session_state.selected_date, format="YYYY-MM-DD", label_visibility="collapsed")
    st.markdown('<div style=\'text-align: center; font-size: 24px\'><strong>'+f'{st.session_state.selected_date.strftime("%Y-%m-%d")}'+'</div>', unsafe_allow_html=True)
    
    searched_df = searched_df[searched_df["trans_date"].dt.date == st.session_state.selected_date]
    st.dataframe(searched_df[selected_columns], column_config=column_config)