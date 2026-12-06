from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.generation_error import GenerationError

GenerateImageErrorBody: TypeAlias = GenerationError | Error | RawError


@dataclass(frozen=True, slots=True)
class _GenerateImageError:
    def map(self, status_code: int, content: bytes) -> GenerateImageErrorBody:
        match status_code:
            case 400 | 402 | 409:
                return decode_json[GenerationError](content)
            case 401 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


generate_image_error_mapper: Final[ErrorMapper[GenerateImageErrorBody]] = _GenerateImageError()
