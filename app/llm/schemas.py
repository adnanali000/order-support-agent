from enum import Enum
from pydantic import BaseModel, Field

class SupportIntent(str, Enum):
    FAQ = "faq"
    ORDER_STATUS = "order_status"
    CANCEL_REQUEST = "cancel_request"
    UNKNOWN = "unknown"


class TokenUsage(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0


class AskRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)

class AskResponse(BaseModel):
    intent: SupportIntent
    answer: str
    needs_order_id: bool
    model: str
    usage: TokenUsage


