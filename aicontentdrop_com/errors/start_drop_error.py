from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.unions.drop_not_found import DropNotFound
from ..models.unions.v1_engine_runs_response import V1EngineRunsResponse

StartDropErrorBody: TypeAlias = DropError | Error | DropNotFound | V1EngineRunsResponse | RawError


@dataclass(frozen=True, slots=True)
class _StartDropError:
    def map(self, status_code: int, content: bytes) -> StartDropErrorBody:
        match status_code:
            case 400 | 402 | 403 | 500:
                return decode_json[DropError](content)
            case 401:
                return decode_json[Error](content)
            case 404:
                return decode_json[DropNotFound](content)
            case 429:
                return decode_json[V1EngineRunsResponse](content)
            case _:
                return RawError(status_code, content)


start_drop_error_mapper: Final[ErrorMapper[StartDropErrorBody]] = _StartDropError()
