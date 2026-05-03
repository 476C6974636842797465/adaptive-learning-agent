"""LangGraph-based adaptive learning agent."""
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from app.models.schemas import AgentResponse
from app.config import get_settings

SYSTEM_PROMPT = """You are an adaptive learning tutor. Your role is to:
1. Assess the student's current knowledge level
2. Identify knowledge gaps and misconceptions
3. Recommend appropriate learning materials
4. Adjust difficulty based on performance
5. Provide encouraging, constructive feedback

Always be patient, supportive, and pedagogically sound."""

async def run_learning_agent(
    learner_id: str,
    message: str,
    context: dict | None = None,
) -> AgentResponse:
    settings = get_settings()

    llm = ChatOpenAI(
        model="gpt-4o",
        api_key=settings.openai_api_key,
        temperature=0.7,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=message),
    ]

    response = await llm.ainvoke(messages)

    return AgentResponse(
        message=response.content,
        next_actions=["review_material", "take_quiz"],
    )
