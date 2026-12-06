from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.reference_error_model import ReferenceErrorModel
from ..models.unions.drop_not_found import DropNotFound
from ..models.unions.v1_engine_analyze_response import V1EngineAnalyzeResponse
from ..models.unions.v1_engine_analyze_response_analyze_reference import V1EngineAnalyzeResponseAnalyzeReference

AnalyzeReferenceErrorBody: TypeAlias = (
    V1EngineAnalyzeResponse
    | Error
    | ReferenceErrorModel
    | DropNotFound
    | V1EngineAnalyzeResponseAnalyzeReference
    | DropError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _AnalyzeReferenceError:
    def map(self, status_code: int, content: bytes) -> AnalyzeReferenceErrorBody:
        match status_code:
            case 400:
                return decode_json[V1EngineAnalyzeResponse](content)
            case 401:
                return decode_json[Error](content)
            case 403 | 408 | 413 | 415 | 503:
                return decode_json[ReferenceErrorModel](content)
            case 404:
                return decode_json[DropNotFound](content)
            case 429:
                return decode_json[V1EngineAnalyzeResponseAnalyzeReference](content)
            case 500:
                return decode_json[DropError](content)
            case _:
                return RawError(status_code, content)


analyze_reference_error_mapper: Final[ErrorMapper[AnalyzeReferenceErrorBody]] = _AnalyzeReferenceError()
