from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetApiIndexErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetApiIndexError:
    def map(self, status_code: int, content: bytes) -> GetApiIndexErrorBody:
        match status_code:
            case 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_api_index_error_mapper: Final[ErrorMapper[GetApiIndexErrorBody]] = _GetApiIndexError()
