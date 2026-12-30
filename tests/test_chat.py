import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.mark.parametrize(
    "question, language_input, expected_language",
    [
        ("Where is the library?", "en", "en"),
        ("图书馆在哪里？", "zh", "zh"),
        ("Di mana perpustakaan?", "id", "id"),
        ("   Where is the library?   ", "en", "en"),
        ("Where is the library?", " EN ", "en"),
        ("图书馆在哪里？", " ZH ", "zh"),
        ("Di mana perpustakaan?", " ID ", "id"),
    ],
    ids=[
        "english",
        "chinese",
        "indonesian",
        "question-with-whitespace",
        "normalize-english",
        "normalize-chinese",
        "normalize-indonesian",
    ],
)
def test_valid_chat_request(
    question: str,
    language_input: str,
    expected_language: str,
) -> None:
    """Verify successful chat requests and language normalization."""
    payload = {
        "question": question,
        "answer_language": language_input,
    }

    response = client.post("/chat", json=payload)

    assert response.status_code == 200
    assert response.json() == {
        "answer": "Retrieval is not implemented yet.",
        "answer_language": expected_language,
        "sources": [],
    }


@pytest.mark.parametrize(
    "payload, expected_field, expected_error",
    [
        (
            {"question": "   ", "answer_language": "en"},
            "question",
            "value_error",
        ),
        (
            {"question": "", "answer_language": "en"},
            "question",
            "string_too_short",
        ),
        (
            {"question": "Where is the library?", "answer_language": "fr"},
            "answer_language",
            "literal_error",
        ),
        (
            {"answer_language": "en"},
            "question",
            "missing",
        ),
        (
            {"question": "Where is the library?"},
            "answer_language",
            "missing",
        ),
        (
            {"question": 123, "answer_language": "en"},
            "question",
            "string_type",
        ),
    ],
    ids=[
        "whitespace-only-question",
        "empty-question",
        "unsupported-language",
        "missing-question",
        "missing-language",
        "invalid-question-type",
    ],
)
def test_invalid_chat_request(
    payload: dict[str, object],
    expected_field: str,
    expected_error: str,
) -> None:
    """Verify that invalid requests return structured validation errors."""
    response = client.post("/chat", json=payload)

    assert response.status_code == 422

    errors = response.json()["detail"]

    assert any(
        error["loc"] == ["body", expected_field]
        and error["type"] == expected_error
        for error in errors
    )


def test_chat_get_not_allowed() -> None:
    """Verify that the chat endpoint rejects GET requests."""
    response = client.get("/chat")

    assert response.status_code == 405
