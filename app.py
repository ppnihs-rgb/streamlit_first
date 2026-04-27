import streamlit as st
import pandas as pd
import time

st.set_page_config(
    page_title="MBTI 맞추기 퀴즈",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("MBTI 맞추기 퀴즈 🧠")
st.markdown("### Streamlit 과제 제출용 애플리케이션")

st.write("""
로그인 후 제시되는 선택형 질문들에 대답한 결과들을 종합하여 해당 유저의 MBTI를 추측해주는 퀴즈를 제작했습니다.
""")

st.info("2025404014 박혜신")

if 'login_state' not in st.session_state:
    st.session_state.login_state = False

if 'login_user' not in st.session_state:
    st.session_state.login_user = ""

@st.cache_data
def load_mbti_info():
    time.sleep(1)
    data = pd.DataFrame({
        '구분': ['E', 'I', 'S', 'N', 'T', 'F', 'J', 'P'],
        '의미': [
            '외향형: 사람들과 함께 있을 때 에너지를 얻음',
            '내향형: 혼자만의 시간에서 에너지를 얻음',
            '감각형: 현실적이고 구체적인 정보를 선호함',
            '직관형: 상상과 가능성을 중요하게 봄',
            '사고형: 논리와 기준을 중시함',
            '감정형: 감정과 관계를 중시함',
            '판단형: 계획적이고 정리된 방식을 선호함',
            '인식형: 자유롭고 유연한 방식을 선호함'
        ]
    })
    return data

st.sidebar.header("사이드바 메뉴")
menu = st.sidebar.selectbox(
    "원하는 기능을 선택하세요:",
    ["첫 화면", "로그인", "MBTI 맞추기 퀴즈", "캐싱 설명"]
)

if menu == "첫 화면":
    st.header("첫 화면")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("학번/이름")
        st.write("학번: 2025404014")
        st.write("이름: 박혜신")

    with col2:
        st.subheader("앱 소개")
        st.write("이 앱은 MBTI 성향을 추측하는 퀴즈형 Streamlit 앱입니다.")
        st.write("로그인 후 질문에 답하면 답변들을 분석한 MBTI 결과가 표시됩니다.")

    st.success("첫 화면 조건을 만족했습니다.")

elif menu == "로그인":
    st.header("로그인")

    st.write("아이디와 비밀번호를 입력하세요.")
    st.caption("테스트용 아이디: abcd / 비밀번호: 1234")

    user_id = st.text_input("아이디")
    user_pw = st.text_input("비밀번호")

    if st.button("로그인"):
        if user_id == "abcd" and user_pw == "1234":
            st.session_state.login_state = True
            st.session_state.login_user = user_id
            st.success("로그인 성공!")
        else:
            st.session_state.login_state = False
            st.error("로그인 실패! 아이디 또는 비밀번호를 다시 확인해주세요.")

    if st.session_state.login_state:
        st.info(f"현재 로그인 상태입니다. 사용자: {st.session_state.login_user}")
    else:
        st.warning("현재 로그아웃 상태입니다.")

elif menu == "MBTI 맞추기 퀴즈":
    st.header("MBTI 맞추기 퀴즈")

    if st.session_state.login_state == False:
        st.warning("먼저 로그인 메뉴에서 로그인해주세요.")
    else:
        st.success(f"{st.session_state.login_user}님, MBTI 맞추기 퀴즈를 시작합니다.")

        st.write("각 질문에서 자신의 성격과 더 맞는 답을 선택해주세요.")

        col1, col2 = st.columns(2)

        with col1:
            q1 = st.radio(
                "1. 쉬는 날 나는?",
                ["친구들과 만나서 논다", "혼자 집에서 쉬는걸 선호한다"]
            )

            q2 = st.radio(
                "2. 정보를 받아들일 때 나는?",
                ["현실적이고 구체적인 내용을 선호한다", "여러 가능성을 생각하며 상상력이 풍부한 편이다"]
            )

        with col2:
            q3 = st.radio(
                "3. 결정을 내릴 때 나는?",
                ["논리와 기준을 먼저 생각한다", "사람의 감정과 관계를 먼저 생각한다"]
            )

            q4 = st.radio(
                "4. 계획에 대해 나는?",
                ["미리 계획을 세우는 편이다", "상황에 따라 유연하게 행동하는 편이다"]
            )

        if st.button("MBTI 결과 확인하기"):
            mbti = ""

            if q1 == "친구들과 만나서 논다":
                mbti += "E"
            else:
                mbti += "I"

            if q2 == "현실적이고 구체적인 내용을 선호한다":
                mbti += "S"
            else:
                mbti += "N"

            if q3 == "논리와 기준을 먼저 생각한다":
                mbti += "T"
            else:
                mbti += "F"

            if q4 == "미리 계획을 세우는 편이다":
                mbti += "J"
            else:
                mbti += "P"

            st.subheader("최종 결과 확인")
            st.write(f"당신의 예상 MBTI는 **{mbti}** 입니다.")

            if mbti in ["ENFP", "INFP"]:
                st.success("감성과 상상력이 풍부한 유형입니다.")
            elif mbti in ["ENTJ", "INTJ", "ESTJ", "ISTJ"]:
                st.success("계획적이고 목표 지향적인 유형입니다.")
            elif mbti in ["ESFJ", "ISFJ", "ENFJ", "INFJ"]:
                st.info("사람과의 관계를 중요시하는 유형입니다.")
            else:
                st.info("상황에 맞춰 유연하게 행동하는 유형입니다.")

            st.balloons()

            st.markdown("### MBTI 기준표")
            mbti_data = load_mbti_info()
            st.dataframe(mbti_data)

elif menu == "캐싱 설명":
    st.header("캐싱 기능")

    st.write("""
    MBTI 표를 불러올 때 캐싱 기능을 사용했습니다.
    기준표처럼 반복해서 사용되는 데이터는 매번 새로 만드는 대신 캐시에 저장해두면
    앱의 실행 속도를 높이고 불필요한 반복 작업을 줄일 수 있기 때문에 사용했습니다.
    """)

    st.code("""
@st.cache_data
def load_mbti_info():
    time.sleep(1)
    data = pd.DataFrame({
        '구분': ['E', 'I', 'S', 'N', 'T', 'F', 'J', 'P'],
        '의미': [
            '외향형', '내향형', '감각형', '직관형',
            '사고형', '감정형', '판단형', '인식형'
        ]
    })
    return data
""", language="python")

    if st.button("캐싱 데이터 불러오기"):
        with st.spinner("데이터 로딩 중..."):
            mbti_data = load_mbti_info()
            st.success("데이터 로딩 완료!")
            st.dataframe(mbti_data)
            st.info("두 번째 실행부터는 캐싱된 결과가 더 빠르게 표시됩니다.")