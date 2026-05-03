# API Documentation — Adaptive Learning Agent

## Base URL
`http://localhost:8000/api/v1`

## Endpoints

### Learners
| Method | Path | Description |
|--------|------|-------------|
| POST | `/learners/` | Create a new learner profile |
| GET | `/learners/{id}` | Get learner by ID |
| PUT | `/learners/{id}/knowledge` | Update knowledge state |

### Curriculum
| Method | Path | Description |
|--------|------|-------------|
| GET | `/curriculum/lessons` | List lessons (filterable) |
| POST | `/curriculum/lessons` | Create a new lesson |
| GET | `/curriculum/recommend/{learner_id}` | Get personalized recommendation |

### Assessments
| Method | Path | Description |
|--------|------|-------------|
| POST | `/assessments/submit` | Submit assessment result |
| GET | `/assessments/history/{learner_id}` | Get assessment history |

### Agent
| Method | Path | Description |
|--------|------|-------------|
| POST | `/agent/chat` | Chat with the adaptive learning agent |

## Authentication
JWT-based authentication via `Authorization: Bearer <token>` header.

## Rate Limits
- 100 requests/minute per user
- Agent chat: 20 requests/minute per user
