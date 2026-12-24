"""API tests. They use a fake model, so no key or network is needed."""
import importlib
import sys

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def forget_settings():
    """Make the next import read the settings again."""
    package = sys.modules["app"]
    for name in ("config", "llm"):
        sys.modules.pop(f"app.{name}", None)
        if hasattr(package, name):
            delattr(package, name)


@pytest.fixture
def llm(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test")
    monkeypatch.setenv("LLM_MODEL", "test-model")
    forget_settings()
    return importlib.import_module("app.llm")


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_ask_returns_answer_and_usage(llm, monkeypatch):
    fake = {"answer": "Hi", "model": "test-model", "input_tokens": 3, "output_tokens": 1, "seconds": 0.1}
    monkeypatch.setattr(llm, "ask_llm", lambda question: fake)
    response = client.post("/ask", json={"question": "Hello"})
    assert response.status_code == 200
    assert response.json() == fake


def test_ask_reports_model_errors(llm, monkeypatch):
    def fail(question):
        raise llm.LLMError("Rate limit hit")

    monkeypatch.setattr(llm, "ask_llm", fail)
    response = client.post("/ask", json={"question": "Hello"})
    assert response.status_code == 502
    assert response.json()["detail"] == "Rate limit hit"


def test_ask_without_key_returns_503(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "your-key-here")
    forget_settings()
    assert client.post("/ask", json={"question": "Hello"}).status_code == 503


def test_ask_rejects_empty_question():
    assert client.post("/ask", json={"question": ""}).status_code == 422
