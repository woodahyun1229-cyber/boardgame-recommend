import streamlit as st
import requests
import os

# FastAPI 주소 (Docker Compose 환경에서는 서비스 이름 사용)
API_URL = os.getenv("API_URL", "http://backend:8000")

# ──────────────────────────────────────────────
# 페이지 설정
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="🎲 보드게임 추천",
    page_icon="🎲",
    layout="centered",
)

# ──────────────────────────────────────────────
# 커스텀 스타일
# ──────────────────────────────────────────────
st.markdown(
    """
    <style>
    .game-card {
        background: linear-gradient(135deg, #1e1e2e 0%, #2a2a4a 100%);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 16px;
        border: 1px solid #3a3a5c;
        color: #e0e0e0;
    }
    .game-title {
        font-size: 1.4em;
        font-weight: 700;
        margin-bottom: 4px;
        color: #ffffff;
    }
    .game-desc {
        font-size: 0.95em;
        color: #b0b0c8;
        margin: 8px 0 12px;
    }
    .game-tag {
        display: inline-block;
        background: #3a3a5c;
        border-radius: 8px;
        padding: 4px 10px;
        margin-right: 6px;
        margin-bottom: 6px;
        font-size: 0.82em;
        color: #c8c8e0;
    }
    .match-score {
        font-size: 1.6em;
        font-weight: 800;
        color: #7c6ff7;
    }
    .reason-item {
        font-size: 0.88em;
        color: #b0b0c8;
        padding: 2px 0;
    }
    .header-emoji {
        font-size: 3em;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ──────────────────────────────────────────────
# 헤더
# ──────────────────────────────────────────────
st.markdown('<div class="header-emoji">🎲🃏🎯</div>', unsafe_allow_html=True)
st.markdown(
    "<h1 style='text-align:center;'>보드게임 추천</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center; color:gray;'>조건을 입력하면 딱 맞는 보드게임을 찾아드립니다</p>",
    unsafe_allow_html=True,
)

st.divider()

# ──────────────────────────────────────────────
# 사용자 입력 폼
# ──────────────────────────────────────────────
st.subheader("🎮 어떤 게임을 찾고 있나요?")

col1, col2 = st.columns(2)

with col1:
    num_players = st.slider(
        "👥 함께 하는 인원 수",
        min_value=1,
        max_value=8,
        value=4,
        help="본인 포함 총 인원 수를 선택하세요",
    )

    difficulty = st.selectbox(
        "📊 원하는 난이도",
        options=["하", "중", "상"],
        index=1,
        help="하: 쉽고 가벼운 게임 / 중: 적당한 전략 / 상: 복잡하고 깊은 게임",
    )

with col2:
    max_duration = st.select_slider(
        "⏱️ 최대 플레이 시간 (분)",
        options=[15, 30, 45, 60, 90, 120],
        value=45,
        help="한 판에 투자할 수 있는 최대 시간",
    )

    genre = st.selectbox(
        "📁 선호 장르",
        options=["상관없음", "전략", "파티", "가족", "협력"],
        index=0,
    )

mood = st.radio(
    "🎭 오늘의 분위기",
    options=["경쟁", "협력", "웃음", "몰입"],
    horizontal=True,
    help="경쟁: 치열한 승부 / 협력: 함께 이기기 / 웃음: 가볍고 재밌게 / 몰입: 깊이 빠져들기",
)

st.divider()

# ──────────────────────────────────────────────
# 추천 요청
# ──────────────────────────────────────────────
if st.button("🎲 보드게임 추천받기", type="primary", use_container_width=True):
    payload = {
        "num_players": num_players,
        "max_duration": max_duration,
        "difficulty": difficulty,
        "genre": genre,
        "mood": mood,
    }

    with st.spinner("추천 게임을 찾고 있습니다..."):
        try:
            resp = requests.post(f"{API_URL}/recommend", json=payload, timeout=10)
            resp.raise_for_status()
            games = resp.json()
        except requests.exceptions.ConnectionError:
            st.error("❌ 백엔드 서버에 연결할 수 없습니다. FastAPI가 실행 중인지 확인하세요.")
            st.stop()
        except requests.exceptions.RequestException as e:
            st.error(f"❌ 요청 중 오류가 발생했습니다: {e}")
            st.stop()

    if not games:
        st.warning("😅 조건에 맞는 게임을 찾지 못했어요. 조건을 조금 넓혀보세요!")
    else:
        st.subheader(f"🏆 추천 결과 (총 {len(games)}개)")

        for i, game in enumerate(games):
            rank_emoji = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"][i]

            reasons_html = "".join(
                f'<div class="reason-item">{r}</div>' for r in game["match_reasons"]
            )

            card_html = f"""
            <div class="game-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <div class="game-title">{rank_emoji} {game['image']} {game['name']}</div>
                        <div class="game-desc">{game['description']}</div>
                        <span class="game-tag">👥 {game['players']}</span>
                        <span class="game-tag">⏱️ {game['duration']}분</span>
                        <span class="game-tag">📊 난이도 {game['difficulty']}</span>
                        <span class="game-tag">📁 {game['genre']}</span>
                    </div>
                    <div style="text-align:center; min-width:80px;">
                        <div class="match-score">{game['match_score']}</div>
                        <div style="font-size:0.75em; color:#7c6ff7;">매칭점수</div>
                    </div>
                </div>
                <div style="margin-top:12px; padding-top:10px; border-top:1px solid #3a3a5c;">
                    {reasons_html}
                </div>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)

# ──────────────────────────────────────────────
# 푸터
# ──────────────────────────────────────────────
st.divider()
st.caption("ℹ️ 이 앱은 Streamlit(프론트엔드) + FastAPI(백엔드)로 구현되었습니다.")
