import streamlit as st

st.title("📋 전체 세트메뉴 리스트")

popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

# 기존 반복문을 활용해 화면에 text로 출력
for popcorn in popcorn_options:
    for drink in drink_options:
        st.write(f"• **세트메뉴:** {popcorn} 팝콘, {drink}")