from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI(title="보드게임 추천 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ──────────────────────────────────────────────
# 보드게임 데이터베이스
# ──────────────────────────────────────────────

GAMES = [
    {
        "name": "카탄",
        "players": (3, 4),
        "difficulty": "중",
        "duration": 60,
        "genre": "전략",
        "description": "자원을 교환하고 도시를 건설하며 섬을 개척하는 전략 게임",
        "image": "🏝️",
    },
    {
        "name": "스플렌더",
        "players": (2, 4),
        "difficulty": "하",
        "duration": 30,
        "genre": "전략",
        "description": "보석 토큰을 모아 카드를 구매하며 점수를 쌓는 엔진 빌딩 게임",
        "image": "💎",
    },
    {
        "name": "코드네임",
        "players": (4, 8),
        "difficulty": "하",
        "duration": 20,
        "genre": "파티",
        "description": "단어 힌트로 팀원들이 정답 카드를 맞히는 팀 대결 파티 게임",
        "image": "🕵️",
    },
    {
        "name": "텔레스트레이션",
        "players": (4, 8),
        "difficulty": "하",
        "duration": 20,
        "genre": "파티",
        "description": "그림과 글을 번갈아 전달하며 벌어지는 웃음 가득한 전화기 게임",
        "image": "🎨",
    },
    {
        "name": "루미큐브",
        "players": (2, 4),
        "difficulty": "하",
        "duration": 30,
        "genre": "가족",
        "description": "숫자 타일을 조합하여 세트와 연속 배열을 만드는 클래식 가족 게임",
        "image": "🔢",
    },
    {
        "name": "글룸헤이븐",
        "players": (1, 4),
        "difficulty": "상",
        "duration": 120,
        "genre": "전략",
        "description": "카드 기반 전투와 시나리오를 진행하는 대형 협력 던전 탐험 게임",
        "image": "⚔️",
    },
    {
        "name": "아줄",
        "players": (2, 4),
        "difficulty": "중",
        "duration": 40,
        "genre": "전략",
        "description": "아름다운 타일을 배치하여 벽면을 꾸미는 추상 전략 게임",
        "image": "🎭",
    },
    {
        "name": "뱅!",
        "players": (4, 7),
        "difficulty": "하",
        "duration": 30,
        "genre": "파티",
        "description": "보안관, 부관, 무법자, 배신자로 역할을 나눠 대결하는 서부 카드 게임",
        "image": "🤠",
    },
    {
        "name": "팬데믹",
        "players": (2, 4),
        "difficulty": "중",
        "duration": 45,
        "genre": "협력",
        "description": "전 세계에 퍼진 질병을 팀원과 협력하여 치료하는 협동 전략 게임",
        "image": "🦠",
    },
    {
        "name": "디셉션: 홍콩 살인사건",
        "players": (4, 8),
        "difficulty": "중",
        "duration": 20,
        "genre": "파티",
        "description": "법의학자의 힌트로 살인 도구와 단서를 추리하는 정체 숨김 추리 게임",
        "image": "🔍",
    },
    {
        "name": "7 원더스",
        "players": (3, 7),
        "difficulty": "중",
        "duration": 30,
        "genre": "전략",
        "description": "고대 문명을 이끌며 카드 드래프트로 불가사의를 건설하는 문명 게임",
        "image": "🏛️",
    },
    {
        "name": "할리갈리",
        "players": (2, 6),
        "difficulty": "하",
        "duration": 15,
        "genre": "가족",
        "description": "같은 과일이 5개가 되면 종을 먼저 치는 순발력 카드 게임",
        "image": "🍓",
    },
    {
        "name": "테라포밍 마스",
        "players": (1, 5),
        "difficulty": "상",
        "duration": 120,
        "genre": "전략",
        "description": "기업을 운영하며 화성의 환경을 개조하는 대형 엔진 빌딩 전략 게임",
        "image": "🚀",
    },
    {
        "name": "러브레터",
        "players": (2, 4),
        "difficulty": "하",
        "duration": 15,
        "genre": "가족",
        "description": "단 16장의 카드로 상대를 탈락시키는 간결한 블러핑·추리 게임",
        "image": "💌",
    },
    {
        "name": "한나비",
        "players": (2, 5),
        "difficulty": "중",
        "duration": 25,
        "genre": "협력",
        "description": "자신의 패를 볼 수 없는 상태에서 힌트를 주고받아 불꽃을 완성하는 협력 게임",
        "image": "🎆",
    },
    {
        "name": "다빈치 코드",
        "players": (2, 4),
        "difficulty": "하",
        "duration": 20,
        "genre": "가족",
        "description": "상대의 숫자 타일 배열을 논리적으로 추리하여 맞히는 추리 게임",
        "image": "🧩",
    },
    {
        "name": "위치크래프트",
        "players": (3, 5),
        "difficulty": "하",
        "duration": 30,
        "genre": "파티",
        "description": "마을에 숨은 마녀를 찾아내는 역할극 기반 정체 숨김 게임",
        "image": "🧙",
    },
    {
        "name": "브라스: 버밍엄",
        "players": (2, 4),
        "difficulty": "상",
        "duration": 120,
        "genre": "전략",
        "description": "산업 혁명 시대에 운하와 철도를 건설하며 경제를 발전시키는 게임",
        "image": "🏭",
    },
    {
        "name": "딕싯",
        "players": (3, 6),
        "difficulty": "하",
        "duration": 30,
        "genre": "파티",
        "description": "몽환적인 그림에 힌트를 붙여 나만의 카드를 맞히게 하는 상상력 게임",
        "image": "🌙",
    },
    {
        "name": "티켓 투 라이드",
        "players": (2, 5),
        "difficulty": "하",
        "duration": 45,
        "genre": "가족",
        "description": "기차 카드를 모아 목적지를 연결하는 노선을 완성하는 여행 게임",
        "image": "🚂",
    },
]


# ──────────────────────────────────────────────
# 요청/응답 모델
# ──────────────────────────────────────────────

class RecommendRequest(BaseModel):
    num_players: int          # 인원수
    max_duration: int         # 최대 플레이 시간(분)
    difficulty: str           # 하 / 중 / 상
    genre: str                # 전략 / 파티 / 가족 / 협력 / 상관없음
    mood: str                 # 경쟁 / 협력 / 웃음 / 몰입


class GameOut(BaseModel):
    name: str
    players: str
    difficulty: str
    duration: int
    genre: str
    description: str
    image: str
    match_score: int          # 매칭 점수 (100점 만점)
    match_reasons: list[str]  # 추천 이유


# ──────────────────────────────────────────────
# 추천 로직
# ──────────────────────────────────────────────

MOOD_GENRE_MAP = {
    "경쟁": ["전략"],
    "협력": ["협력"],
    "웃음": ["파티"],
    "몰입": ["전략", "협력"],
}


def score_game(game: dict, req: RecommendRequest) -> tuple[int, list[str]]:
    """게임과 사용자 입력 간 매칭 점수를 계산합니다."""
    score = 0
    reasons: list[str] = []

    # 1) 인원 수 적합도 (0~30점)
    min_p, max_p = game["players"]
    if min_p <= req.num_players <= max_p:
        score += 30
        reasons.append(f"✅ {req.num_players}명 플레이 가능 ({min_p}~{max_p}인)")
    elif abs(req.num_players - min_p) == 1 or abs(req.num_players - max_p) == 1:
        score += 10
        reasons.append(f"⚠️ 인원이 살짝 맞지 않지만 변형 룰로 가능")

    # 2) 플레이 시간 적합도 (0~25점)
    if game["duration"] <= req.max_duration:
        score += 25
        reasons.append(f"✅ 플레이 시간 {game['duration']}분 (제한 {req.max_duration}분 이내)")
    elif game["duration"] <= req.max_duration + 15:
        score += 10
        reasons.append(f"⚠️ 시간이 조금 초과하지만 빠른 진행 시 가능")

    # 3) 난이도 적합도 (0~20점)
    if game["difficulty"] == req.difficulty:
        score += 20
        reasons.append(f"✅ 원하는 난이도 '{req.difficulty}'와 일치")
    elif (req.difficulty == "중") or (game["difficulty"] == "중"):
        score += 10
        reasons.append(f"⚠️ 난이도 차이가 크지 않음")

    # 4) 장르 적합도 (0~15점)
    if req.genre == "상관없음":
        score += 10
        reasons.append("✅ 장르 제한 없음")
    elif game["genre"] == req.genre:
        score += 15
        reasons.append(f"✅ 선호 장르 '{req.genre}'와 일치")

    # 5) 분위기 적합도 (0~10점)
    preferred_genres = MOOD_GENRE_MAP.get(req.mood, [])
    if game["genre"] in preferred_genres:
        score += 10
        reasons.append(f"✅ '{req.mood}' 분위기에 어울림")

    return score, reasons


@app.post("/recommend", response_model=list[GameOut])
def recommend(req: RecommendRequest):
    scored = []
    for game in GAMES:
        s, r = score_game(game, req)
        if s > 0:
            scored.append((s, r, game))

    scored.sort(key=lambda x: (-x[0], random.random()))
    top = scored[:5]

    results = []
    for s, r, g in top:
        results.append(
            GameOut(
                name=g["name"],
                players=f"{g['players'][0]}~{g['players'][1]}인",
                difficulty=g["difficulty"],
                duration=g["duration"],
                genre=g["genre"],
                description=g["description"],
                image=g["image"],
                match_score=s,
                match_reasons=r,
            )
        )
    return results


@app.get("/health")
def health():
    return {"status": "ok"}
