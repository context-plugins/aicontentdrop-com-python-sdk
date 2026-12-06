from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

AskNaturalLanguageGetErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _AskNaturalLanguageGetError:
    def map(self, status_code: int, content: bytes) -> AskNaturalLanguageGetErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


ask_natural_language_get_error_mapper: Final[
    ErrorMapper[AskNaturalLanguageGetErrorBody]
] = _AskNaturalLanguageGetError()
