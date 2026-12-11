# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **personal study scheduler web application** — a web-based dashboard for managing weekly learning goals and activities using **Flask** (Python backend) with HTML/CSS/JavaScript frontend.

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML, CSS, JavaScript (served by Flask)
- **Purpose**: Display and manage weekly learning plans organized by 6 key milestones
- **Status**: MVP dashboard with daily activity tracking and milestone visualization
- **Design**: Black & white theme for a professional, distraction-free interface

## Directory Structure

```
├── app/                      # Flask application package
│   ├── __init__.py          # Flask app factory
│   ├── routes.py            # Route handlers
│   ├── templates/           # HTML templates
│   │   ├── index.html       # Dashboard page
│   │   └── schedule.html    # Timetable page
│   └── static/              # CSS and static assets
│       ├── style.css        # Global styles (black & white theme)
│       └── schedule.css     # Timetable-specific styles
├── run.py                    # Application entry point
├── requirements.txt          # Python dependencies
└── venv/                     # Virtual environment (not committed)
```

## Development Commands

### Setup & Installation

```powershell
# Windows: Activate virtual environment
.\venv\Scripts\activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```powershell
# Start development server (runs on http://localhost:5000)
python run.py
```

### Project Milestones

- [x] **Phase 1**: Project structure and virtual environment setup
- [x] **Phase 2**: Flask app with basic routes and templates
- [x] **Phase 3**: Dashboard page with today's schedule
- [x] **Phase 4**: Timetable page (full week Mon-Fri, 09:00-18:00)
- [x] **Phase 5**: Black & white theme styling
- [ ] **Phase 6**: Add course editing functionality (add/edit/delete courses)
- [ ] **Phase 7**: Persistent storage (database integration)
- [ ] **Phase 8**: Import/export timetable (ICS format)
- [ ] **Phase 9**: Mobile responsiveness enhancements
- [ ] **Phase 10**: Deployment preparation

## Key Architecture Notes

- **Routes**: Two main routes — `/` (dashboard) and `/schedule` (timetable)
- **Styling**: Black (`#1a1a1a`, `#2d2d2d`) and white (`#ffffff`, `#f5f5f5`) palette with grays for variation
- **Course Colors**: Courses are categorized by subject (기초과학, 컴퓨터, 외국어, 실험) with different shades of gray
- **Responsive Design**: Tables adapt to smaller screens; grid layouts use CSS Grid for flexibility

## Important Files

- **App entry point**: `run.py`
- **Templates**: `app/templates/index.html` (dashboard), `app/templates/schedule.html` (timetable)
- **Styling**: `app/static/style.css` (global), `app/static/schedule.css` (timetable)
- **Flask app factory**: `app/__init__.py`

## Development Notes

- **Virtual environment**: Always activate venv before running the app
- **Hot reload**: Flask debug mode is enabled in `run.py`; changes to templates/routes reload automatically
- **Static files**: Place images, fonts, and scripts in `app/static/`
- **Templates**: Flask Jinja2 templates use `{{ url_for(...) }}` for asset paths
- **Color scheme**: Primary dark = `#1a1a1a`, primary light = `#ffffff` — update CSS variables in `style.css` if needed

## Next Steps

- Add database (SQLite/PostgreSQL) for storing courses and schedules
- Implement form for adding/editing courses
- Add API endpoints for CRUD operations on courses
