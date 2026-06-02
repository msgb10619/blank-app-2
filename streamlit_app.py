import streamlit as st

# 타이틀 설정
st.title("🍿 영화관 세트메뉴 고르기")

# 데이터 정의
popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

# 스트림릿 셀렉트박스 위젯 생성
selected_popcorn = st.selectbox("팝콘을 선택하세요:", popcorn_options)
selected_drink = st.selectbox("음료를 선택하세요:", drink_options)

# 구분선
st.divider()

# 선택된 결과 출력
st.subheader("🛒 선택하신 메뉴")
st.success(f"세트메뉴: {selected_popcorn} 팝콘 + {selected_drink}"