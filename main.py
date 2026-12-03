# main.py
# 두근두근 급식실 - 밤하늘 테마 + 별 버튼 + 시상대

import random
import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="⭐")

# 2. 메뉴 이름과 그림 주소 (이름, 주소) 묶음 리스트
menus = [
    ("친환경잡곡밥", "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"),
    ("꿀호떡", "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"),
    ("설렁탕", "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"),
    ("고등어무조림", "https://greatsong.github.io/screens/meal/d/99642e7234.webp"),
    ("시금치나물", "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"),
    ("미트볼데리야끼볶음", "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"),
    ("배추김치", "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"),
]

# 3. 별 개수를 저장할 공간 (처음 한 번만 0으로 시작)
if "hearts" not in st.session_state:
    st.session_state["hearts"] = [0] * len(menus)


# 4. 버튼을 눌렀을 때 실행될 함수
def add_heart(index):
    # index번째 메뉴의 별 개수를 1 올립니다.
    st.session_state["hearts"][index] += 1


# 5. 밤하늘 테마 CSS (배경색, 글자색, 별 떨어지는 효과)
#    random.Random(42)처럼 씨앗(seed)을 고정하면 매번 같은 위치에 별이 만들어져서
#    버튼을 눌러도 별 애니메이션이 끊기지 않아요.
rng = random.Random(42)
star_html = ""
for _ in range(40):
    left = rng.randint(0, 100)             # 가로 위치 (%)
    size = rng.randint(8, 18)              # 별 크기 (px)
    duration = rng.randint(6, 14)          # 떨어지는 데 걸리는 시간 (초)
    delay = rng.randint(0, 14)             # 시작을 늦추는 시간 (초)
    star_html += (
        f'<div class="falling-star" style="left:{left}%; font-size:{size}px; '
        f'animation-duration:{duration}s; animation-delay:-{delay}s;">★</div>'
    )

st.markdown(
    """
<style>
/* 어두운 남색 배경 */
.stApp {
    background: linear-gradient(180deg, #050a24 0%, #0b1445 100%);
}
/* 위쪽 기본 메뉴줄도 투명하게 */
header[data-testid="stHeader"] {
    background: transparent;
}
/* 글자색을 밝게 */
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span, .stApp label {
    color: #f5f3ff;
}
/* 떨어지는 별 */
.falling-star {
    position: fixed;
    top: -30px;
    color: #ffe066;
    opacity: 0.8;
    pointer-events: none;   /* 별이 클릭을 방해하지 않도록 */
    z-index: 0;
    animation-name: fall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}
@keyframes fall {
    0%   { transform: translateY(0) rotate(0deg); opacity: 0; }
    10%  { opacity: 0.9; }
    100% { transform: translateY(110vh) rotate(360deg); opacity: 0.2; }
}
/* 별 버튼 꾸미기 */
.stApp button {
    background-color: #1c2766;
    border: 1px solid #ffe066;
}
.stApp button p {
    color: #ffe066;
    font-weight: bold;
}
/* 시상대 */
.podium {
    display: flex;
    justify-content: center;
    align-items: flex-end;
    gap: 10px;
    margin: 10px 0 30px 0;
}
.podium-slot {
    width: 30%;
    text-align: center;
}
.podium-slot img {
    width: 80px;
    height: 80px;
    object-fit: cover;
    border-radius: 12px;
    border: 2px solid #ffe066;
}
.podium-name {
    color: #f5f3ff;
    font-weight: bold;
    font-size: 14px;
    margin: 4px 0;
    min-height: 20px;
}
.podium-block {
    background: linear-gradient(180deg, #ffe066, #c9a227);
    color: #0b1445;
    font-weight: bold;
    font-size: 20px;
    border-radius: 8px 8px 0 0;
    padding-top: 8px;
}
</style>
"""
    + f'<div>{star_html}</div>',
    unsafe_allow_html=True,
)

# 6. 앱 제목
st.title("🌙 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 7. 시상대 만들기
st.markdown("### 🏆 별을 가장 많이 받은 메뉴")

hearts = st.session_state["hearts"]

# 별이 많은 순서대로 번호(index)를 정렬하고, 위에서 3개만 가져와요.
ranking = sorted(range(len(menus)), key=lambda i: hearts[i], reverse=True)[:3]

# 시상대 모양: 2등 - 1등 - 3등 순서로 배치 (등수 번호, 블록 높이, 메달)
slots = [(1, 100, "🥈 2등"), (0, 140, "🥇 1등"), (2, 70, "🥉 3등")]

podium_html = '<div class="podium">'
for rank_idx, height, medal in slots:
    menu_index = ranking[rank_idx]
    if hearts[menu_index] > 0:
        # 별을 1개 이상 받은 메뉴만 시상대에 올려요.
        name, url = menus[menu_index]
        podium_html += (
            f'<div class="podium-slot"><img src="{url}">'
            f'<div class="podium-name">{name}</div>'
            f'<div class="podium-block" style="height:{height}px;">'
            f'{medal}<br>⭐ {hearts[menu_index]}</div></div>'
        )
    else:
        # 아직 별이 없으면 빈 시상대만 보여요.
        podium_html += (
            f'<div class="podium-slot"><div class="podium-name"></div>'
            f'<div class="podium-block" style="height:{height}px; opacity:0.35;">'
            f'{medal}<br>-</div></div>'
        )
podium_html += "</div>"

st.markdown(podium_html, unsafe_allow_html=True)

st.divider()

# 8. 메뉴를 한 줄씩 보여 주기
for i, (menu, image_url) in enumerate(menus):
    # 세 칸: 왼쪽 그림 / 가운데 이름 / 오른쪽 별 버튼
    col1, col2, col3 = st.columns([2, 3, 2])

    with col1:
        st.image(image_url, use_container_width=True)

    with col2:
        st.write(f"### {menu}")

    with col3:
        st.button(
            f"⭐ {st.session_state['hearts'][i]}",
            key=f"heart_{i}",       # 번호로 만든 key라서 겹치지 않아요
            on_click=add_heart,     # 눌렀을 때 실행할 함수
            args=(i,),              # 함수에 넘겨 줄 값 (메뉴 번호)
        )
