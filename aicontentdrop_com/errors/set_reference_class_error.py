from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.reference_error_model import ReferenceErrorModel
from ..models.unions.drop_not_found import DropNotFound

SetReferenceClassErrorBody: TypeAlias = DropError | Error | ReferenceErrorModel | DropNotFound | RawError


@dataclass(frozen=True, slots=True)
class _SetReferenceClassError:
    def map(self, status_code: int, content: bytes) -> SetReferenceClassErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return decode_json[DropError](content)
            case 401 | 429:
                return decode_json[Error](content)
            case 403:
                return decode_json[ReferenceErrorModel](content)
            case 404:
                return decode_json[DropNotFound](content)
            case _:
                return RawError(status_code, content)


set_reference_class_error_mapper: Final[ErrorMapper[SetReferenceClassErrorBody]] = _SetReferenceClassError()
