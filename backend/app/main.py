from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import learner, curriculum, assessment, agent
from app.config import get_settings

app = FastAPI(
    title="Adaptive Learning Agent API",
    version="0.1.0",
    description="AI-powered adaptive learning platform with LangGraph agents",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(learner.router, prefix="/api/v1/learners", tags=["learners"])
app.include_router(curriculum.router, prefix="/api/v1/curriculum", tags=["curriculum"])
app.include_router(assessment.router, prefix="/api/v1/assessments", tags=["assessments"])
app.include_router(agent.router, prefix="/api/v1/agent", tags=["agent"])

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "adaptive-learning-agent"}
