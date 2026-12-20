from app.llm.schemas import AskRequest, AskResponse, SupportIntent
from app.llm.prompts import build_messages

def ask_support(payload: AskRequest) -> AskResponse:
    messages = build_messages(payload.message)
    user_text = messages[1]["content"]
    return AskResponse(
        intent = SupportIntent.FAQ,
        answer = f"Stub answer for: {user_text}",
        needs_order_id = False,
    )