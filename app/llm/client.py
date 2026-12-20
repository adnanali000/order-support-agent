from openai import AsyncOpenAI
from app.core.config import get_settings
from app.llm.schemas import TokenUsage

_client: AsyncOpenAI | None = None

def get_openai_client() -> AsyncOpenAI:
    global _client
    if _client is None:
        settings = get_settings()
        _client = AsyncOpenAI(api_key=settings.openai_api_key)
    return _client

async def complete_chat(messages: list[dict[str, str]]) -> tuple[str, TokenUsage]:
    settings = get_settings()
    client = get_openai_client()
    completion = await client.chat.completions.create(
        model = settings.openai_model,
        temperature = settings.openai_temperature,
        response_format = {"type": "json_object"},
        messages = messages,
        max_tokens = settings.openai_max_tokens,
    )

    content = completion.choices[0].message.content or "{}"
    usage = completion.usage
    token_usage = TokenUsage(
        prompt_tokens = usage.prompt_tokens if usage else 0,
        completion_tokens = usage.completion_tokens if usage else 0,
        total_tokens = usage.total_tokens if usage else 0,
    )
    return content, token_usage