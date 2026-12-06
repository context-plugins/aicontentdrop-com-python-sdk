from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.generation_error import GenerationError

GenerateVideoErrorBody: TypeAlias = GenerationError | Error | RawError


@dataclass(frozen=True, slots=True)
class _GenerateVideoError:
    def map(self, status_code: int, content: bytes) -> GenerateVideoErrorBody:
        match status_code:
            case 400 | 402 | 409:
                return decode_json[GenerationError](content)
            case 401 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


generate_video_error_mapper: Final[ErrorMapper[GenerateVideoErrorBody]] = _GenerateVideoError()
