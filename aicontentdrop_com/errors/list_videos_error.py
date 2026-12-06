from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListVideosErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListVideosError:
    def map(self, status_code: int, content: bytes) -> ListVideosErrorBody:
        match status_code:
            case 401 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_videos_error_mapper: Final[ErrorMapper[ListVideosErrorBody]] = _ListVideosError()
