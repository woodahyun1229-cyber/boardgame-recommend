# 🎲 보드게임 추천 웹 애플리케이션

Streamlit + FastAPI + Docker + AWS EC2 기반의 보드게임 추천 서비스입니다.


## 개발 배경 및 필요성

#### 기존 사용자 경험의 한계
많은 이용자가 친구들과 보드게임 카페를 주기적으로 방문하지만, 수많은 게임의 종류와 복잡한 규칙 앞에서 선택의 어려움을 겪습니다. 이로 인해 새로운 게임을 탐색하기보다 '항상 했던 익숙한 게임(예: 루미큐브, 할리갈리 등)'만 반복해서 플레이하게 되는 선택의 고착화 현상이 발생합니다.

#### 프로젝트의 목적
본 프로젝트는 이러한 문제를 해결하기 위해 이용자의 현재 상황(동반 인원, 플레이 제한 시간)과 성향(선호하는 테마 및 장르)을 실시간으로 입력받아 최적의 보드게임을 제안하는 웹 애플리케이션을 개발하고자 합니다.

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
