from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetAgentSkillsIndexErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetAgentSkillsIndexError:
    def map(self, status_code: int, content: bytes) -> GetAgentSkillsIndexErrorBody:
        match status_code:
            case 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_agent_skills_index_error_mapper: Final[ErrorMapper[GetAgentSkillsIndexErrorBody]] = _GetAgentSkillsIndexError()
