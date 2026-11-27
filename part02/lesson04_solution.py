import pandas as pd
import streamlit as st

data = {"subject":["sub1", "sub2", "sub3"],
        "score":[80, 90, 100]}

df = pd.DataFrame(data).set_index("subject", drop=False)
st.dataframe(df, hide_index=True)
st.bar_chart(df["score"], width= 300)
st.metric("평균", f"{df["score"].mean()}점")