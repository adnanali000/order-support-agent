from fastapi.testclient import TestClient


def test_support_ask_stub(client: TestClient) -> None:
    response = client.post(
        "/support/ask",
        json={"message": "What is the refund if I cancel?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["intent"] == "faq"
    assert body["needs_order_id"] is False
    assert "refund" in body["answer"].lower()