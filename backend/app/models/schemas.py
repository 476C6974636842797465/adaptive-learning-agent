from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class DifficultyLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"

class LearnerProfile(BaseModel):
    id: Optional[str] = None
    name: str
    email: str
    current_level: DifficultyLevel = DifficultyLevel.BEGINNER
    knowledge_state: dict = Field(default_factory=dict)
    learning_style: Optional[str] = None
    created_at: Optional[datetime] = None

class LessonContent(BaseModel):
    id: Optional[str] = None
    topic: str
    difficulty: DifficultyLevel
    content_type: str  # "text", "quiz", "exercise", "video"
    content: dict
    prerequisites: list[str] = []
    estimated_minutes: int = 15

class AssessmentResult(BaseModel):
    learner_id: str
    lesson_id: str
    score: float = Field(ge=0, le=1)
    time_spent_seconds: int
    responses: list[dict] = []
    mastery_update: Optional[dict] = None

class AgentRequest(BaseModel):
    learner_id: str
    message: str
    context: Optional[dict] = None

class AgentResponse(BaseModel):
    message: str
    recommended_lesson: Optional[LessonContent] = None
    knowledge_update: Optional[dict] = None
    next_actions: list[str] = []
