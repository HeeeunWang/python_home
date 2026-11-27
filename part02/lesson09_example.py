import time
from pathlib import Path
import pandas as pd
import streamlit as st

st.title("캐시로 읽기 속도 비교")
csv_path = "../data/sales.csv"

@st.cache_data(ttl=10) 
# 함수의 실행 결과를 캐싱하는 기능
# ttl = n : n초 동안 캐시 유지
# calculate("Tom", age = 25, weight = 60) 에 해당하는 캐시만 삭제 
#   > calculate.clear("Tom", 25, 60)
#   > calculate.clear("Tom", weight = 60, age = 25)

def load(path):
    time.sleep(1)
    return pd.read_csv(path)

start = time.perf_counter()
df = load(csv_path)
elapsed = time.perf_counter() - start
st.dataframe(df, hide_index= True)
st.write(f"읽기 시간: {elapsed:.2f}초")

if st.button("캐시삭제"):
    load.clear()
    st.info("다음 실행에서는 파일을 다시 읽습니다.")

# 처음 로드 : 1.03
# 새로고침 : 0
# 캐시 삭제 후 새로고침 : 1.01