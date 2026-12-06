from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.unions.drop_not_found import DropNotFound

ListLanesErrorBody: TypeAlias = DropError | Error | DropNotFound | RawError


@dataclass(frozen=True, slots=True)
class _ListLanesError:
    def map(self, status_code: int, content: bytes) -> ListLanesErrorBody:
        match status_code:
            case 400 | 500:
                return decode_json[DropError](content)
            case 401 | 429:
                return decode_json[Error](content)
            case 404:
                return decode_json[DropNotFound](content)
            case _:
                return RawError(status_code, content)


list_lanes_error_mapper: Final[ErrorMapper[ListLanesErrorBody]] = _ListLanesError()
