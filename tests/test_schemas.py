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
    """Test that valid questions are accepted without modifying their text."""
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
        {"answer_language": "en"},
        {},
    ],
)
def test_reject_invalid_payload(
    payload: dict[str, object],
) -> None:
    """Test that invalid request payloads are rejected."""
    with pytest.raises(ValidationError):
        ChatRequest.model_validate(payload)


@pytest.mark.parametrize(
    "language_input, expected_language",
    [
        ("EN", "en"),
        ("En", "en"),
        ("ZH", "zh"),
        ("Zh", "zh"),
        ("ID", "id"),
        ("Id", "id"),
        (" EN ", "en"),
        (" zh ", "zh"),
        ("\tID\n", "id"),
    ],
)
def test_normalize_language_codes(
    language_input: str,
    expected_language: str,
) -> None:
    """Test that language codes are stripped and normalized to lowercase."""
    request = ChatRequest.model_validate(
        {
            "question": "Where is the library?",
            "answer_language": language_input,
        }
    )

    assert request.answer_language == expected_language
