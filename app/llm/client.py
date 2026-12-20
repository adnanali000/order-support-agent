from openai import AsyncOpenAI
from app.core.config import get_settings

_client: AsyncOpenAI | None = None

def get_openai_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        settings = get_settings()
        _client = AsyncOpenAI(api_key=settings.openai_api_key)
    return _client

async def complete_chat(messages: list[dict[str, str]]) -> str:
    settings = get_settings()
    client = get_openai_client()
    completion = await client.chat.completions.create(
        model = settings.openai_model,
        temperature = settings.openai_temperature,
        response_format = {"type": "json_object"},
        messages = messages,
    )
    return completion.choices[0].message.content or "{}"