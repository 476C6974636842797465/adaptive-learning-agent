<div align="center">

# 🧠 Adaptive Learning Agent

**AI-powered personalized tutoring that adapts to every learner's pace, style, and mastery level.**

[![CI](https://github.com/your-username/adaptive-learning-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/adaptive-learning-agent/actions)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Features](#features) · [Architecture](#architecture) · [Quick Start](#quick-start) · [API](#api-reference) · [Roadmap](#roadmap)

</div>

---

## Features

- **LangGraph Agent** — Multi-step reasoning tutor with tool-calling for curriculum lookup, quiz generation, and knowledge assessment
- **Bayesian Knowledge Tracing** — Real-time per-skill mastery estimation using BKT parameters (P(L₀), P(T), P(S), P(G))
- **Adaptive Difficulty** — Automatically adjusts lesson complexity based on learner performance
- **Embedding-Based Recommendations** — Content similarity search via OpenAI embeddings for personalized lesson ordering
- **Progress Dashboard** — Visual mastery bars, assessment history, and learning trajectory charts
- **Multi-Tenant RLS** — Row-Level Security policies for isolated learner data in Supabase

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Backend** | FastAPI, LangChain, LangGraph, SQLAlchemy (async), PyTorch, scikit-learn |
| **Frontend** | Next.js 14, React 18, Tailwind CSS, Recharts |
| **Database** | Supabase PostgreSQL, pgvector |
| **Infra** | Docker Compose, Google Cloud Run, GitHub Actions CI |

## Architecture

```
┌──────────────┐     ┌───────────────────┐     ┌──────────────┐
│   Next.js    │────▶│    FastAPI         │────▶│  Supabase    │
│   Frontend   │◀────│    Backend         │◀────│  PostgreSQL  │
└──────────────┘     └───────┬───────────┘     └──────────────┘
                             │
                    ┌────────▼────────┐
                    │   LangGraph     │
                    │   Agent         │
                    │   ┌───────────┐ │
                    │   │ Knowledge │ │
                    │   │ Tracer    │ │
                    │   └───────────┘ │
                    │   ┌───────────┐ │
                    │   │ Curriculum│ │
                    │   │ Planner   │ │
                    │   └───────────┘ │
                    └─────────────────┘
```

## Quick Start

### Prerequisites

- Python 3.11+, Node.js 20+, Docker & Docker Compose
- OpenAI API key, Supabase project (or use local Docker Postgres)

### 1. Clone & Configure

```bash
git clone https://github.com/your-username/adaptive-learning-agent.git
cd adaptive-learning-agent
cp .env.example .env
# Fill in OPENAI_API_KEY, SUPABASE_URL, SUPABASE_KEY
```

### 2. Run with Docker Compose

```bash
docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |

### 3. Local Development (without Docker)

```bash
# Backend
cd backend && python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend && npm install && npm run dev
```

### 4. Run Tests

```bash
pip install pytest pytest-cov httpx
pytest tests/ -v --cov=backend/app
```

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application
│   │   ├── config.py               # Pydantic settings
│   │   ├── models/                 # Pydantic schemas & SQLAlchemy models
│   │   ├── routes/                 # API endpoints (learner, curriculum, assessment, agent)
│   │   ├── services/               # Business logic (learning_agent, knowledge_tracer)
│   │   └── utils/                  # Embeddings, helpers
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/app/                    # Next.js pages
│   ├── src/components/             # ChatPanel, ProgressDashboard
│   └── src/lib/                    # API client
├── infra/
│   ├── docker-compose.yml
│   ├── cloudbuild.yaml             # GCP Cloud Build
│   ├── cloudrun.yaml               # Cloud Run service config
│   └── supabase/schema.sql         # Database schema + RLS
├── notebooks/
│   ├── 01_eda.ipynb                # Exploratory data analysis
│   └── 02_model_training.ipynb     # Model training pipeline
├── tests/                          # pytest test suite
├── scripts/                        # setup.sh, deploy.sh, seed_db.py
├── docs/                           # Architecture & API documentation
└── .github/workflows/ci.yml        # CI pipeline
```

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/learners/` | Create learner profile |
| `GET` | `/api/v1/learners/{id}` | Get learner details |
| `PUT` | `/api/v1/learners/{id}/knowledge` | Update knowledge state |
| `GET` | `/api/v1/curriculum/lessons` | List lessons (filterable) |
| `POST` | `/api/v1/curriculum/lessons` | Create lesson |
| `GET` | `/api/v1/curriculum/recommend/{id}` | Personalized recommendation |
| `POST` | `/api/v1/assessments/submit` | Submit assessment |
| `POST` | `/api/v1/agent/chat` | Chat with adaptive tutor |

Full interactive docs at `http://localhost:8000/docs`

## Roadmap

- [x] Core FastAPI backend with CRUD endpoints
- [x] LangGraph-based adaptive tutoring agent
- [x] Bayesian Knowledge Tracing engine
- [x] Next.js frontend with chat and progress views
- [x] Docker Compose + Cloud Run deployment
- [ ] Spaced repetition scheduling (SM-2 algorithm)
- [ ] Multi-modal content support (video, interactive exercises)
- [ ] LangSmith observability integration
- [ ] A/B testing framework for pedagogical strategies
- [ ] Mobile-responsive PWA with offline mode
- [ ] LTI integration for LMS platforms (Canvas, Moodle)

## Contributing

1. Fork the repo and create a feature branch
2. Write tests for new functionality
3. Ensure `pytest` and `ruff check` pass
4. Submit a pull request with a clear description

## License

[MIT](LICENSE) — built by Hanxing Zhang
