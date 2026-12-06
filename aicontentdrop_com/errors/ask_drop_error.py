from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.drop_error import DropError
from ..models.error import Error
from ..models.unions.drop_not_found import DropNotFound
from ..models.unions.v1_engine_chat_response import V1EngineChatResponse

AskDropErrorBody: TypeAlias = DropError | Error | DropNotFound | V1EngineChatResponse | RawError


@dataclass(frozen=True, slots=True)
class _AskDropError:
    def map(self, status_code: int, content: bytes) -> AskDropErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 500 | 503:
                return decode_json[DropError](content)
            case 401:
                return decode_json[Error](content)
            case 404:
                return decode_json[DropNotFound](content)
            case 429:
                return decode_json[V1EngineChatResponse](content)
            case _:
                return RawError(status_code, content)


ask_drop_error_mapper: Final[ErrorMapper[AskDropErrorBody]] = _AskDropError()
