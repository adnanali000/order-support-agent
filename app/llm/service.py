from app.llm.schemas import AskRequest, AskResponse, SupportIntent
from app.llm.prompts import build_messages
import json
from fastapi import HTTPException, status
from app.llm.client import complete_chat

async def ask_support(payload: AskRequest) -> AskResponse:
    messages = build_messages(payload.message)
    raw = await complete_chat(messages)

    try:
        data = json.loads(raw)
        intent = SupportIntent(data.get("intent", "unknown"))
        answer = str(data.get("answer", "")).strip()
        needs_order_id = bool(data.get("needs_order_id", False))
    except (json.JSONDecodeError, ValueError) as exc:
        raise HTTPException(
            status_code = status.HTTP_502_BAD_GATEWAY,
            detail = "Model return invalid structured output"
        ) from exc
    
    return AskResponse(
        intent = intent,
        answer = answer or "I could not produce an answer.",
        needs_order_id = needs_order_id,
    )