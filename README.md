# BugFlow – Intelligent Software Defect Tracking System

Flask + SQLite/SQLAlchemy backend, multi-page HTML/CSS/JS frontend, interactive analytics, role-based access control (RBAC), sprint management, and security & usability testing modules.

## Modules

| # | Module | URL | Description |
| :--- | :--- | :--- | :--- |
| 1 | Dashboard | `/dashboard` (also `/`) | KPIs, defect summary, recent activity |
| 2 | Projects | `/projects` | Create and manage projects and issue counts |
| 3 | Issues | `/issues` | Create, assign, filter, and update bug status/severity |
| 4 | Sprints | `/sprints` | Create/start sprints and track sprint progress |
| 5 | Analytics | `/analytics` | Defect trends, severity/status breakdown, resolution metrics |
| 6 | Security & Usability | `/security` | RBAC verification, SQLi/XSS input validation, usability logs |

Sign in / create account: `/login`

## Run locally (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
