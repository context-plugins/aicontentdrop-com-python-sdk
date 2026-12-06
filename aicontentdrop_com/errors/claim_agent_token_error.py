from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ClaimAgentTokenErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ClaimAgentTokenError:
    def map(self, status_code: int, content: bytes) -> ClaimAgentTokenErrorBody:
        match status_code:
            case 401 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


claim_agent_token_error_mapper: Final[ErrorMapper[ClaimAgentTokenErrorBody]] = _ClaimAgentTokenError()
