# main.py
# 두근두근 급식실 - 밤하늘 테마 + 별 버튼 + 동점 가능한 시상대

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


# 5. 떨어지는 별 만들기
#    seed를 고정하면 버튼을 눌러도 별 위치가 바뀌지 않아요.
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

# 6. 밤하늘 테마 CSS
st.markdown(
    """
<style>
/* 어두운 남색 배경 */
.stApp {
    background: linear-gradient(180deg, #050a24 0%, #0b1445 100%);
}
header[data-testid="stHeader"] {
    background: transparent;
}
/* 글자색을 밝게 */
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span, .stApp label {
    color: #f5f3ff;
}
/* 메뉴 목록 사진 크기: 칸 너비의 75% (3/4) */
.stApp [data-testid="stImage"] img {
    width: 75% !important;
    border-radius: 10px;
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
    flex: 1;
    text-align: center;
}
/* 같은 등수의 음식들을 나란히 놓는 줄 */
.podium-foods {
    display: flex;
    justify-content: center;
    align-items: flex-end;
    gap: 6px;
    flex-wrap: wrap;
}
/* 시상대 사진 크기: 64px의 3/4 = 48px */
.podium-food img {
    width: 48px;
    height: 48px;
    object-fit: cover;
    border-radius: 10px;
    border: 2px solid #ffe066;
}
.podium-name {
    color: #f5f3ff;
    font-weight: bold;
    font-size: 13px;
    margin: 4px 0;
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

# 7. 앱 제목
st.title("🌙 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 8. 시상대 만들기
st.markdown("### 🏆 별을 가장 많이 받은 메뉴")

hearts = st.session_state["hearts"]

# 등수 계산 (동점은 같은 등수, 등수는 1, 2, 3 연달아)
#   1) 별이 1개 이상인 점수를 중복 없이 모아 큰 순서로 정렬해요.
#   2) 그 점수가 몇 번째로 큰지가 곧 등수예요.
#   예) 별이 5, 5, 3, 1 -> 점수 목록 [5, 3, 1] -> 등수 1, 1, 2, 3
distinct_scores = sorted(set(h for h in hearts if h > 0), reverse=True)

places = {1: [], 2: [], 3: []}  # 등수별로 메뉴 번호를 모아 둘 곳
for i in range(len(menus)):
    if hearts[i] == 0:
        continue  # 별이 없는 메뉴는 시상대에 올리지 않아요
    rank = distinct_scores.index(hearts[i]) + 1
    if rank <= 3:
        places[rank].append(i)

# 시상대 배치 순서: 2등 - 1등 - 3등 (등수, 블록 높이, 메달 글자)
slots = [(2, 100, "🥈 2등"), (1, 140, "🥇 1등"), (3, 70, "🥉 3등")]

podium_html = '<div class="podium">'
for rank, height, medal in slots:
    members = places[rank]
    podium_html += '<div class="podium-slot"><div class="podium-foods">'
    if members:
        # 같은 등수의 모든 메뉴를 나란히 보여 줘요.
        for i in members:
            name, url = menus[i]
            podium_html += (
                f'<div class="podium-food"><img src="{url}">'
                f'<div class="podium-name">{name}</div></div>'
            )
        score_text = f"⭐ {hearts[members[0]]}"
        opacity = 1
    else:
        # 아직 아무도 없는 자리는 흐리게 보여요.
        score_text = "-"
        opacity = 0.35
    podium_html += (
        f'</div><div class="podium-block" style="height:{height}px; opacity:{opacity};">'
        f"{medal}<br>{score_text}</div></div>"
    )
podium_html += "</div>"

st.markdown(podium_html, unsafe_allow_html=True)

st.divider()

# 9. 메뉴를 한 줄씩 보여 주기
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
