from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.unions.drop_not_found import DropNotFound

UnshareDropErrorBody: TypeAlias = DropError | Error | DropNotFound | RawError


@dataclass(frozen=True, slots=True)
class _UnshareDropError:
    def map(self, status_code: int, content: bytes) -> UnshareDropErrorBody:
        match status_code:
            case 400 | 500:
                return decode_json[DropError](content)
            case 401 | 429:
                return decode_json[Error](content)
            case 404:
                return decode_json[DropNotFound](content)
            case _:
                return RawError(status_code, content)


unshare_drop_error_mapper: Final[ErrorMapper[UnshareDropErrorBody]] = _UnshareDropError()
