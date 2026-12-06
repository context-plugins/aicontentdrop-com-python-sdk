from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.reference_error_model import ReferenceErrorModel
from ..models.unions.drop_not_found import DropNotFound
from ..models.unions.v1_engine_references_response import V1EngineReferencesResponse
from ..models.unions.v1_engine_references_response_create_reference import V1EngineReferencesResponseCreateReference

CreateReferenceErrorBody: TypeAlias = (
    V1EngineReferencesResponse
    | Error
    | ReferenceErrorModel
    | DropNotFound
    | V1EngineReferencesResponseCreateReference
    | DropError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateReferenceError:
    def map(self, status_code: int, content: bytes) -> CreateReferenceErrorBody:
        match status_code:
            case 400:
                return decode_json[V1EngineReferencesResponse](content)
            case 401:
                return decode_json[Error](content)
            case 403 | 408 | 413 | 415 | 503:
                return decode_json[ReferenceErrorModel](content)
            case 404:
                return decode_json[DropNotFound](content)
            case 429:
                return decode_json[V1EngineReferencesResponseCreateReference](content)
            case 500:
                return decode_json[DropError](content)
            case _:
                return RawError(status_code, content)


create_reference_error_mapper: Final[ErrorMapper[CreateReferenceErrorBody]] = _CreateReferenceError()
