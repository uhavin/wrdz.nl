from typing import Any, ClassVar

from pydantic import BaseModel, Field, field_validator


class SearchPattern(BaseModel):
    MAX_MATCH_LENGTH: ClassVar[int] = 40
    PATTERN: ClassVar[str] = r"^(?:\d{1,2};)?[a-z0-9.]+(?:;\d{1,2})?$"

    pattern: str = Field(pattern=PATTERN, max_length=MAX_MATCH_LENGTH)

    @field_validator("pattern")
    @classmethod
    def validate_pattern(cls, value: Any):
        parts: list[str] = value.split(";")
        if len(parts) == 1 and "." not in parts[0]:
            raise ValueError(
                "Search without wildcard or leading/trailing blanks "
                "would only match your search term."
            )

        if all(part.isdigit() for part in parts):
            raise ValueError(
                "Cannot distinguish between the leading/trailing blanks and your "
                "search pattern. Tip: add a `.` to your pattern and reduce your "
                "leading or trailing blank amount with 1."
            )

        match_length = 0

        parsed_parts = []
        for part in parts:
            if part.isdigit():
                match_length += int(part)
                parsed_parts.append("." * int(part))
            else:
                match_length += len(part)
                parsed_parts += part

        if match_length > cls.MAX_MATCH_LENGTH:
            raise ValueError(
                f"Your searched for words of length {match_length}; "
                f"this is longer than the allowed max of {cls.MAX_MATCH_LENGTH}."
            )
        return "".join(parsed_parts)


class Word(BaseModel):
    normalized: str
    originals: set[str]


class SearchResponse(BaseModel):
    results: list[Word]
