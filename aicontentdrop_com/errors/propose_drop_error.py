from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.unions.drop_not_found import DropNotFound
from ..models.unions.v1_engine_runs_propose_response import V1EngineRunsProposeResponse

ProposeDropErrorBody: TypeAlias = DropError | Error | DropNotFound | V1EngineRunsProposeResponse | RawError


@dataclass(frozen=True, slots=True)
class _ProposeDropError:
    def map(self, status_code: int, content: bytes) -> ProposeDropErrorBody:
        match status_code:
            case 400 | 422 | 500 | 503:
                return decode_json[DropError](content)
            case 401:
                return decode_json[Error](content)
            case 404:
                return decode_json[DropNotFound](content)
            case 429:
                return decode_json[V1EngineRunsProposeResponse](content)
            case _:
                return RawError(status_code, content)


propose_drop_error_mapper: Final[ErrorMapper[ProposeDropErrorBody]] = _ProposeDropError()
