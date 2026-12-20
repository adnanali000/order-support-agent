from app.llm.schemas import AskRequest, AskResponse, SupportIntent

def ask_support(payload: AskRequest) -> AskResponse:
    return AskResponse(
        intent = SupportIntent.FAQ,
        answer = f"Stub answer for: {payload.message}",
        needs_order_id = False,
    )