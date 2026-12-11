# 📅 스케줄러 (Scheduler)

간단한 대학 시간표 관리 웹 대시보드입니다. Flask 기반의 가볍고 직관적인 인터페이스로 주간 시간표를 한눈에 볼 수 있습니다.

## ✨ 기능

- **대시보드**: 오늘의 수업 목록과 주간 통계 표시
- **시간표**: 월~금요일 풀타임 대학 시간표 (09:00 - 18:00)
- **블랙 & 화이트 테마**: 깔끔하고 전문적인 디자인
- **반응형 디자인**: 모바일 기기에서도 사용 가능

## 🚀 빠른 시작

### 1. 가상 환경 활성화

```powershell
# Windows
.\venv\Scripts\activate.ps1

# macOS/Linux
source venv/bin/activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 개발 서버 시작

```bash
python run.py
```

서버가 실행되면 브라우저에서 `http://localhost:5000`으로 접속하세요.

## 📁 프로젝트 구조

```
schduler_make_using_claude/
├── app/
│   ├── __init__.py              # Flask 앱 팩토리
│   ├── routes.py                # 라우트 정의
│   ├── templates/
│   │   ├── index.html           # 대시보드 페이지
│   │   └── schedule.html        # 시간표 페이지
│   └── static/
│       ├── style.css            # 글로벌 스타일
│       └── schedule.css         # 시간표 스타일
├── run.py                       # 앱 진입점
├── requirements.txt             # 의존성
└── venv/                        # 가상 환경
```

## 📚 기술 스택

- **Backend**: Flask 3.0.0
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Black & White theme

## 🎨 시간표 정보

**요일**: 월 ~ 금 (5일)  
**시간**: 09:00 ~ 18:00  
**점심시간**: 12:00 ~ 13:00  

### 과목 카테고리

| 카테고리 | 과목 예시 |
|---------|---------|
| 기초과학 | 선형대수학, 미적분학, 데이터 구조, 세미나 |
| 컴퓨터 | 프로그래밍, 웹개발 |
| 외국어 | English Communication |
| 실험 | 물리학 실험 |

## 📋 마일스톤

- ✅ 프로젝트 구조 및 가상환경 구성
- ✅ Flask 앱 및 라우트 설정
- ✅ 대시보드 페이지
- ✅ 주간 시간표 페이지
- ✅ 블랙 & 화이트 테마 적용
- ⬜ 과목 추가/수정 기능
- ⬜ 데이터베이스 통합
- ⬜ 시간표 내보내기 (ICS)
- ⬜ 모바일 최적화
- ⬜ 배포 준비

## 🔧 개발 중 주의사항

- **Static 파일**: CSS, JavaScript는 `app/static/`에 저장
- **템플릿**: Jinja2 템플릿 사용 (`app/templates/`)
- **Hot Reload**: Debug 모드 활성화되어 있으므로 파일 변경 시 자동 새로고침
- **환경 변수**: `.env` 파일로 관리 (커밋하지 않기)

## 📝 라이선스

이 프로젝트는 개인 학습 목적의 프로젝트입니다.

## 👨‍💻 작성자

Claude Code와 함께 작성
