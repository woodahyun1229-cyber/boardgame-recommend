# 🎲 보드게임 추천 웹 애플리케이션

Streamlit + FastAPI + Docker + AWS EC2 기반의 보드게임 추천 서비스입니다.

## 프로젝트 구조

```
.
├── front/                # Streamlit 프론트엔드
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── back/                 # FastAPI 백엔드
│   ├── main.py
│   ├── Dockerfile
│   └── requirements.txt
├── docker-compose.yml
└── .gitignore
```

## 실행 방법

### Docker Compose (권장)

```bash
docker-compose up --build -d
```

- Streamlit: `http://<EC2-IP>:8501`
- FastAPI: `http://<EC2-IP>:8000/docs`

### 종료

```bash
docker-compose down
```

## 기능 설명

사용자가 인원 수, 플레이 시간, 난이도, 장르, 분위기를 입력하면 조건에 가장 잘 맞는 보드게임 최대 5개를 추천합니다.

### 흐름

사용자 입력 → Streamlit → FastAPI `/recommend` 호출 → 매칭 점수 계산 → JSON 반환 → Streamlit 결과 표시
