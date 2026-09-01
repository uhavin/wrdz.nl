from typing import Any, ClassVar

from pydantic import BaseModel, Field, field_validator
from pydantic_core import PydanticCustomError


class SearchPattern(BaseModel):
    MAX_MATCH_LENGTH: ClassVar[int] = 40
    PATTERN: ClassVar[str] = r"^(?:\d{1,2};)?[a-z0-9.]+(?:;\d{1,2})?$"

    pattern: str = Field(pattern=PATTERN, max_length=MAX_MATCH_LENGTH)

    @field_validator("pattern")
    @classmethod
    def validate_pattern(cls, value: Any):
        parts: list[str] = value.split(";")
        if len(parts) == 1 and "." not in parts[0]:
            raise PydanticCustomError(
                "value_error",
                "Deze zoekopdracht is overbodig; je zoekt op een exact woord.",
            )

        if all(part.isdigit() for part in parts):
            raise PydanticCustomError(
                "value_error",
                "Met deze zoekopdracht kan ik geen patroon bepalen.",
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
            raise PydanticCustomError(
                "value_error",
                f"Je zoekpatroon genereert een woord van {match_length} letters, dat "
                f"is langer dan het toegestane maximum van {cls.MAX_MATCH_LENGTH}",
            )
        return "".join(parsed_parts)


class Word(BaseModel):
    normalized: str
    originals: str


class SearchResponse(BaseModel):
    results: list[Word]
    message: str
