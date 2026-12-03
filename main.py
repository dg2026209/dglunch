# main.py
# 두근두근 급식실 - 메뉴 그림을 보고 하트를 눌러 보는 스트림릿 앱

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴 이름과 그림 주소를 짝지어 저장 (리스트 안에 (이름, 주소) 묶음)
menus = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"),
]

# 4. 하트 수를 저장할 공간 만들기
#    처음 실행할 때만 모든 메뉴의 하트 수를 0으로 시작합니다.
#    (번호 0~6 순서대로 하트 수를 저장해요)
if "hearts" not in st.session_state:
    st.session_state["hearts"] = [0] * len(menus)


# 5. 버튼을 눌렀을 때 실행될 함수
def add_heart(index):
    # index번째 메뉴의 하트 수를 1 올립니다.
    st.session_state["hearts"][index] += 1


# 6. 메뉴를 한 줄씩 보여 주기
#    enumerate를 쓰면 번호(i)와 (이름, 주소)를 함께 꺼낼 수 있어요.
for i, (menu, image_url) in enumerate(menus):
    # 화면을 세 칸으로 나눠요 (왼쪽: 그림, 가운데: 이름, 오른쪽: 하트 버튼)
    col1, col2, col3 = st.columns([2, 3, 2])

    # 왼쪽 칸: 메뉴 그림
    with col1:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 메뉴 이름
    with col2:
        st.write(f"### {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수가 보여요)
    with col3:
        st.button(
            f"❤️ {st.session_state['hearts'][i]}",
            key=f"heart_{i}",       # 번호로 만든 key라서 절대 겹치지 않아요
            on_click=add_heart,     # 눌렀을 때 실행할 함수
            args=(i,),              # 함수에 넘겨 줄 값 (메뉴 번호)
        )
