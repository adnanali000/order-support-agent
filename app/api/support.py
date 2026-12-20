from fastapi import APIRouter
from app.llm.schemas import AskRequest, AskResponse
from app.llm import service

router = APIRouter(prefix="/support", tags=["support"])

@router.post("/ask", response_model=AskResponse)
async def ask(payload: AskRequest) -> AskResponse:
    return await service.ask_support(payload)