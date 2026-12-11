# 📅 스케줄러 (Scheduler)

간단한 대학 시간표 관리 웹 대시보드입니다. Flask 기반의 가볍고 직관적인 인터페이스로 주간 시간표를 한눈에 볼 수 있습니다.

## ✨ 기능

- **대시보드**: 오늘의 수업 목록과 주간 통계 표시
  - 월간 달력: 오늘 할일을 100% 완료한 날짜에 ✔ 표시, 이전/다음 달 이동 및 월별 달성 일수 표시
- **시간표**: 월~금요일 풀타임 대학 시간표 (09:00 - 18:00)
- **오늘 할일** (`/todo`): 오늘 요일의 마일스톤과 매일 반복 항목을 DB에서 불러와 체크리스트로 표시
  - 체크 시 전체 진행률 게이지와 "매일 반복" / "마일스톤" 보조 게이지가 실시간으로 채워짐
  - 체크 상태는 날짜별로 저장되어 다음 날에는 새 체크리스트로 시작
  - 진행률 100% 달성 시 해당 날짜의 완료 여부와 달성 시각을 DB에 저장하고 "🏆 오늘의 진행 완료!" 표시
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
│   ├── models.py                # DB 모델 (User, Activity, Milestone, DailyCheck, DailyProgress)
│   ├── routes.py                # 라우트 및 API 정의
│   ├── templates/
│   │   ├── index.html           # 대시보드 페이지
│   │   ├── schedule.html        # 시간표 페이지
│   │   ├── todo.html            # 오늘 할일 페이지
│   │   ├── admin.html           # 관리자 페이지
│   │   ├── login.html           # 로그인 페이지
│   │   └── change-password.html # 비밀번호 변경 페이지
│   └── static/
│       ├── style.css            # 글로벌 스타일
│       ├── schedule.css / .js   # 시간표 스타일 및 로직
│       ├── todo.css / .js       # 오늘 할일 게이지 스타일 및 체크 로직
│       └── admin.css / .js      # 관리자 페이지
├── run.py                       # 앱 진입점
├── requirements.txt             # 의존성
├── project_architecture.png     # 아키텍처 다이어그램
└── venv/                        # 가상 환경
```

## 🏗️ 아키텍처

![프로젝트 아키텍처](project_architecture.png)

> 🟨 노란색: 오늘 할일 체크리스트 · 🟦 하늘색: 일일 완료 기록 및 대시보드 달력

## 🔌 오늘 할일 API

| 메서드 | 경로 | 설명 |
|-------|------|------|
| GET | `/api/todo?date=YYYY-MM-DD` | 해당 날짜의 마일스톤 + 매일 반복 항목과 체크 여부 조회 (date 생략 시 오늘) |
| PUT | `/api/todo/<activity_id>` | 체크 상태 저장. Body: `{"date": "YYYY-MM-DD", "checked": true}` |
| GET | `/api/progress?month=YYYY-MM` | 날짜별 진행 기록 조회 (최신순, month 생략 시 전체) |

- 체크 기록은 `daily_checks` 테이블(`DailyCheck` 모델)에 `(activity_id, date)` 단위로 저장됩니다.
- 날짜별 진행 상황은 `daily_progress` 테이블(`DailyProgress` 모델)에 `total`, `done`, `completed`, `completed_at`으로 저장됩니다. 진행률이 100%가 되면 `completed=true`와 달성 시각이 기록되고, 체크를 해제하면 다시 `false`로 돌아갑니다.
- 두 테이블 모두 서버 시작 시 자동 생성됩니다.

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
- ✅ 데이터베이스 통합 (SQLite)
- ✅ 오늘 할일 체크리스트 및 진행률 게이지
- ✅ 일일 완료 기록 저장 및 대시보드 달력 표시
- ⬜ 과목 추가/수정 기능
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
