from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

RunBatchErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _RunBatchError:
    def map(self, status_code: int, content: bytes) -> RunBatchErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


run_batch_error_mapper: Final[ErrorMapper[RunBatchErrorBody]] = _RunBatchError()
