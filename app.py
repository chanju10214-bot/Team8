import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="내 프로젝트", page_icon="📊", layout="wide")

# ---------- 사이드바 ----------
with st.sidebar:
    st.header("설정")
    project_name = st.text_input("프로젝트 이름", "내 프로젝트")
    n_points = st.slider("데이터 개수", 10, 200, 50)
    seed = st.number_input("난수 시드", value=0, step=1)

st.title(f"📊 {project_name}")
st.caption("Streamlit으로 만든 프로젝트 페이지")

tab_intro, tab_data, tab_calc = st.tabs(["소개", "데이터", "계산기"])

# ---------- 소개 ----------
with tab_intro:
    st.subheader("프로젝트 소개")
    st.write("여기에 프로젝트 목적, 팀원, 사용 방법을 적으세요.")
    st.info("이 문장과 아래 탭의 내용은 app.py에서 자유롭게 바꿀 수 있어요.")

# ---------- 데이터 ----------
with tab_data:
    st.subheader("샘플 데이터")
    rng = np.random.default_rng(int(seed))
    df = pd.DataFrame(
        {
            "x": np.arange(n_points),
            "y": np.cumsum(rng.normal(size=n_points)),
        }
    )
    st.line_chart(df.set_index("x"))
    st.dataframe(df, use_container_width=True)
    st.download_button(
        "CSV 다운로드",
        df.to_csv(index=False).encode("utf-8-sig"),
        file_name="data.csv",
        mime="text/csv",
    )

# ---------- 계산기 ----------
with tab_calc:
    st.subheader("간단한 계산기")
    col1, col2, col3 = st.columns(3)
    a = col1.number_input("a", value=3.0)
    b = col2.number_input("b", value=4.0)
    op = col3.selectbox("연산", ["합", "곱", "빗변 √(a²+b²)"])
    if op == "합":
        result = a + b
    elif op == "곱":
        result = a * b
    else:
        result = float(np.hypot(a, b))
    st.metric("결과", f"{result:.4g}")
