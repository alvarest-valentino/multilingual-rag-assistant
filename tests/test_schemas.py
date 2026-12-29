
import pytest
from pydantic import ValidationError

from app.schemas import ChatRequest


@pytest.mark.parametrize(
    "question, answer_language",
    [
        ("Where is the library?", "en"),
        ("图书馆在哪里？", "zh"),
        ("Di mana perpustakaan?", "id"),
        (" Where is the library? ", "en"),
    ],
)
def test_accept_valid_question(
    question: str,
    answer_language: str,
) -> None:
    """Test that valid questions are accepted."""
    request = ChatRequest.model_validate(
        {
            "question": question,
            "answer_language": answer_language,
        }
    )

    assert request.question == question
    assert request.answer_language == answer_language


@pytest.mark.parametrize(
    "payload",
    [
        {"question": "", "answer_language": "en"},
        {"question": "   ", "answer_language": "en"},
        {"question": "Where is the library?", "answer_language": "fr"},
        {"question": "Where is the library?", "answer_language": ""},
        {"question": 123, "answer_language": "en"},
        {"question": "Where is the library?", "answer_language": 123},
        {"question": "图书馆在哪里？"},
    ],
)
def test_reject_invalid_payload(
    payload: dict[str, object],
) -> None:
    """Test that invalid request payloads are rejected."""
    with pytest.raises(ValidationError):
        ChatRequest.model_validate(payload)
