from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

InitiateSignupErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _InitiateSignupError:
    def map(self, status_code: int, content: bytes) -> InitiateSignupErrorBody:
        match status_code:
            case 400 | 429 | 500 | 502:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


initiate_signup_error_mapper: Final[ErrorMapper[InitiateSignupErrorBody]] = _InitiateSignupError()
