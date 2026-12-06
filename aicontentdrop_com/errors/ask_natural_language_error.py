from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

AskNaturalLanguageErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _AskNaturalLanguageError:
    def map(self, status_code: int, content: bytes) -> AskNaturalLanguageErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


ask_natural_language_error_mapper: Final[ErrorMapper[AskNaturalLanguageErrorBody]] = _AskNaturalLanguageError()
