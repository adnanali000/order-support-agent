from openai import AsyncOpenAI
from app.core.config import get_settings

async def complete_chat(messages: list[dict[str, str]]) -> str:
    settings = get_settings()
    client = AsyncOpenAI(api_key=settings.openai_api_key)
    completion = await client.chat.completions.create(
        model = settings.openai_model,
        temperature = settings.openai_temperature,
        response_format = {"type": "json_object"},
        messages = messages,
    )
    return completion.choices[0].message.content or "{}"