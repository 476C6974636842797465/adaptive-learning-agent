# Architecture — Adaptive Learning Agent

## System Overview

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

## Key Components

### 1. Adaptive Agent (LangGraph)
- Multi-step reasoning for personalized tutoring
- Tool-calling for curriculum lookup, quiz generation, and knowledge assessment
- Stateful conversation with memory across sessions

### 2. Bayesian Knowledge Tracing (BKT)
- Estimates per-skill mastery probability
- Updates in real-time as students answer questions
- Parameters: P(L0), P(T), P(S), P(G)

### 3. Curriculum Engine
- Prerequisite graph for content ordering
- Difficulty-adaptive lesson selection
- Embedding-based content similarity for recommendations

### 4. Data Layer (Supabase)
- Learner profiles with JSONB knowledge states
- Vector embeddings for content search (pgvector)
- Row-Level Security for multi-tenant access
