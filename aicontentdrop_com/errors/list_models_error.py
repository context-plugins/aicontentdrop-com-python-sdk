from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListModelsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListModelsError:
    def map(self, status_code: int, content: bytes) -> ListModelsErrorBody:
        match status_code:
            case 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_models_error_mapper: Final[ErrorMapper[ListModelsErrorBody]] = _ListModelsError()
