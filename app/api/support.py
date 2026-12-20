from fastapi import APIRouter
from app.llm.schemas import AskRequest, AskResponse, SupportIntent

router = APIRouter(prefix="/support", tags=["support"])

@router.post("/ask", response_model=AskResponse)
async def ask(payload: AskRequest) -> AskResponse:
    return AskResponse(
        intent = SupportIntent.FAQ,
        answer = f"Stub answer for: {payload.message}",
        needs_order_id = False,
    )