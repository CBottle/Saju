# 🔮 사주보기 - AI 명리학 상담 웹사이트

Python 기반의 AI 명리학 사주 상담 웹 애플리케이션입니다.
Claude API 또는 Gemini API를 활용하여 전문 명리학자의 관점으로 사주를 분석합니다.

## ✨ 주요 기능

### Phase 1: 기본 사주 분석
- 🎯 **생년월일시 기반 사주팔자 계산**
- 📊 **오행 분포 및 음양 분석**
- 💪 **건강운** - 체질과 건강 관리 조언
- 💼 **취업/직업운** - 적성과 추천 직업
- 💕 **연애운** - 연애 스타일과 이상형
- 💒 **결혼운** - 결혼 시기와 배우자 특징

### Phase 2: 궁합 분석
- 🐉 **띠 궁합** - 최고 궁합 띠 추천
- 👤 **이상형 외모** - 생김새와 체형 특징
- 💝 **성격 매칭** - 잘 맞는 성격 유형
- 🎴 **사주 궁합** - 상대방 사주 체크포인트

## 🎨 기술 스택

- **Backend**: FastAPI
- **Frontend**: Jinja2 Templates + Tailwind CSS (반응형)
- **LLM**: Claude API (Anthropic) / Gemini API (Google)
- **Session**: FastAPI SessionMiddleware
- **사주 계산**: 커스텀 Python 로직

## 📦 설치 방법

### 1. 저장소 클론

```bash
git clone <repository-url>
cd Saju
```

### 2. 가상환경 생성 및 활성화

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. 패키지 설치

```bash
pip install -r requirements.txt
```

### 4. 환경변수 설정

`.env.example` 파일을 복사하여 `.env` 파일 생성:

```bash
cp .env.example .env
```

`.env` 파일을 열어 API 키 설정:

```env
# Claude API 사용시
ANTHROPIC_API_KEY=your_claude_api_key_here
DEFAULT_LLM=claude

# 또는 Gemini API 사용시
GOOGLE_API_KEY=your_gemini_api_key_here
DEFAULT_LLM=gemini

# Session 비밀키 (랜덤 문자열로 변경 권장)
SECRET_KEY=your-secret-key-change-this-in-production
```

#### API 키 발급 방법

**Claude API:**
1. https://console.anthropic.com/ 접속
2. 계정 생성/로그인
3. API Keys 메뉴에서 키 발급

**Gemini API:**
1. https://makersuite.google.com/app/apikey 접속
2. Google 계정으로 로그인
3. Create API Key 클릭

## 🚀 실행 방법

### 개발 서버 실행

```bash
python main.py
```

또는

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

서버가 실행되면 브라우저에서 접속:
- **로컬**: http://localhost:8000
- **네트워크**: http://your-ip:8000

## 📱 사용 방법

1. **홈페이지** (`/`) - 서비스 소개 확인
2. **사주 입력** (`/input`) - 생년월일시, 성별 입력
3. **기본 분석** (`/result`) - 전체 운세 확인
4. **카테고리 선택** (`/category/{health|career|love|marriage}`) - 원하는 분야 상세 분석
5. **궁합 분석** (`/compatibility`) - 이상형 특징 확인

## 📂 프로젝트 구조

```
Saju/
├── main.py                 # FastAPI 메인 애플리케이션
├── requirements.txt        # Python 패키지 목록
├── .env                    # 환경변수 (직접 생성)
├── .env.example           # 환경변수 예시
├── .gitignore             # Git 제외 파일
├── README.md              # 프로젝트 문서
│
├── utils/                 # 유틸리티 모듈
│   ├── saju_calculator.py # 사주 계산 로직
│   ├── llm_client.py      # LLM API 클라이언트
│   └── prompts.py         # 프롬프트 템플릿
│
├── templates/             # HTML 템플릿
│   ├── base.html          # 기본 레이아웃
│   ├── index.html         # 랜딩 페이지
│   ├── input.html         # 정보 입력
│   ├── result.html        # 기본 사주 결과
│   ├── category.html      # 카테고리별 분석
│   └── compatibility.html # 궁합 분석
│
└── static/                # 정적 파일
    ├── css/
    └── js/
```

## 🎯 주요 특징

### 1. 명리학자 페르소나
- **중립적이고 이성적인 판단**
- 정통 명리학 이론 기반 (음양오행, 천간지지)
- 과장 없는 객관적 해석

### 2. 반응형 디자인
- Tailwind CSS 사용
- 모바일/태블릿/데스크톱 완벽 지원

### 3. 사용자 궁금증 유발 구조
- 기본 분석 → 카테고리별 상세 분석
- 각 페이지마다 다음 단계 유도
- 궁합 분석으로 최종 유도

### 4. 세션 기반
- 데이터베이스 불필요
- 간단한 세션 관리
- 개인정보 저장 안 함

## 🔧 커스터마이징

### LLM 모델 변경

`utils/llm_client.py` 파일에서 모델 변경 가능:

```python
# Claude
self.model = "claude-3-5-sonnet-20241022"

# Gemini
self.model = "gemini-pro"
```

### 프롬프트 수정

`utils/prompts.py` 파일에서 프롬프트 커스터마이징:

```python
FORTUNE_TELLER_PERSONA = """
당신만의 페르소나 설명...
"""
```

### 스타일 변경

`templates/base.html`의 `<style>` 섹션에서 CSS 수정

## 🐛 문제 해결

### API 키 오류
```
ValueError: ANTHROPIC_API_KEY가 설정되지 않았습니다.
```
→ `.env` 파일에 올바른 API 키를 입력했는지 확인

### 모듈 import 오류
```
ModuleNotFoundError: No module named 'fastapi'
```
→ 가상환경 활성화 후 `pip install -r requirements.txt` 재실행

### 포트 이미 사용 중
```
OSError: [Errno 98] Address already in use
```
→ 다른 포트 사용: `uvicorn main:app --port 8001`

## 📝 라이선스

본 프로젝트는 개인/교육 목적으로 자유롭게 사용 가능합니다.

## ⚠️ 주의사항

- 본 서비스는 **참고용**이며, 중요한 결정은 전문가와 상담하시기 바랍니다.
- API 사용료가 발생할 수 있으니 사용량을 모니터링하세요.
- 개인정보 보호를 위해 프로덕션 환경에서는 HTTPS를 사용하세요.

## 🤝 기여

버그 리포트, 기능 제안, Pull Request 환영합니다!

## 📧 문의

프로젝트 관련 문의사항은 이슈로 등록해주세요.

---

**즐거운 사주 상담 되세요! 🔮**
