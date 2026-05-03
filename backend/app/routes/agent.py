from fastapi import APIRouter
from app.models.schemas import AgentRequest, AgentResponse
from app.services.learning_agent import run_learning_agent

router = APIRouter()

@router.post("/chat", response_model=AgentResponse)
async def chat_with_agent(request: AgentRequest):
    response = await run_learning_agent(
        learner_id=request.learner_id,
        message=request.message,
        context=request.context,
    )
    return response
