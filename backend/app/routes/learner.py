from fastapi import APIRouter, HTTPException
from app.models.schemas import LearnerProfile

router = APIRouter()

# In-memory store (replace with Supabase/DB in production)
_learners: dict[str, LearnerProfile] = {}

@router.post("/", response_model=LearnerProfile)
async def create_learner(profile: LearnerProfile):
    import uuid
    profile.id = str(uuid.uuid4())
    _learners[profile.id] = profile
    return profile

@router.get("/{learner_id}", response_model=LearnerProfile)
async def get_learner(learner_id: str):
    if learner_id not in _learners:
        raise HTTPException(status_code=404, detail="Learner not found")
    return _learners[learner_id]

@router.put("/{learner_id}/knowledge")
async def update_knowledge_state(learner_id: str, knowledge: dict):
    if learner_id not in _learners:
        raise HTTPException(status_code=404, detail="Learner not found")
    _learners[learner_id].knowledge_state.update(knowledge)
    return {"status": "updated", "knowledge_state": _learners[learner_id].knowledge_state}
