
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    """Request schema for the chat endpoint."""

    question: str = Field(
        ...,
        min_length=1,
        description="The question to be answered.",
    )
    answer_language: Literal["id", "en", "zh"]

    @field_validator("question")
    @classmethod
    def reject_whitespace_only(cls, value: str) -> str:
        """Reject questions containing only whitespace."""
        if not value.strip():
            raise ValueError(
                "Question cannot be empty or whitespace only."
            )
        return value

    @field_validator("answer_language", mode="before")
    @classmethod
    def normalize_answer_language(cls, value: object) -> object:
        """Normalize language codes to lowercase before validation."""
        if isinstance(value, str):
            return value.strip().lower()
        return value