import pytest
from fastapi.testclient import TestClient

import main
from exceptions import AIServiceError
from schemas import MacrosEstimate

client = TestClient(main.app)

URL = "/meals/estimate"


@pytest.fixture
def fake_gemini(monkeypatch):
    """Replace the Gemini call with a fake that records the prompts it gets."""
    calls = []

    def fake_ask(prompt: str) -> MacrosEstimate:
        calls.append(prompt)
        return MacrosEstimate(meal=prompt, calories=350, protein=20, carbs=30, fats=15)

    monkeypatch.setattr(main, "ask_gemini_count_calories", fake_ask)
    return calls


def test_estimate_returns_macros(fake_gemini):
    response = client.post(URL, json={"meal": "2 eggs and toast"})

    assert response.status_code == 200
    assert response.json() == {
        "meal": "2 eggs and toast",
        "calories": 350,
        "protein": 20,
        "carbs": 30,
        "fats": 15,
    }
    assert fake_gemini == ["2 eggs and toast"]


@pytest.mark.parametrize(
    "body",
    [
        {},  # missing meal
        {"meal": ""},  # too short
        {"meal": "a" * 501},  # too long
        {"meal": 123},  # wrong type
    ],
)
def test_estimate_rejects_invalid_body(fake_gemini, body):
    response = client.post(URL, json=body)

    assert response.status_code == 422
    assert fake_gemini == []  # Gemini is never called for invalid input


def test_estimate_returns_502_when_ai_service_fails(monkeypatch):
    def failing_ask(prompt: str) -> MacrosEstimate:
        raise AIServiceError("The AI service failed")

    monkeypatch.setattr(main, "ask_gemini_count_calories", failing_ask)

    response = client.post(URL, json={"meal": "2 eggs and toast"})

    assert response.status_code == 502
    assert response.json() == {"detail": "The AI service failed"}
