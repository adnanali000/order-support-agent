from fastapi.testclient import TestClient
from app.llm.prompts import build_messages

def test_support_ask_returns_model_json(client: TestClient, monkeypatch) -> None:
    async def fake_complete_chat(messages: list[dict[str, str]]) -> str:
        assert messages[1]["content"] == "What is the refund if I cancel?"
        return '{"intent":"faq","answer":"Refund depends on cancel timing.","needs_order_id":false}'
    monkeypatch.setattr("app.llm.service.complete_chat", fake_complete_chat)
    response = client.post(
        "/support/ask",
        json={"message": "What is the refund if I cancel?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == "faq"
    assert body["needs_order_id"] is False
    assert "refund" in body["answer"].lower()


def test_build_messages_has_system_and_user() -> None:
    messages = build_messages("Where is my order?")
    assert messages[0]["role"] == "system"
    assert "cannot see the database" in messages[0]["content"]
    assert messages[1] == {"role": "user", "content": "Where is my order?"}