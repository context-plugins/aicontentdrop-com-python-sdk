from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_skill import AgentSkill, AgentSkillDict


class AgentSkillsIndex(SdkBaseModel):
    """Agent Skills Discovery 0.2.0 index."""

    schema_value: Optional[str] = Field(default=UNSET, alias="$schema")
    skills: list[AgentSkill]


class AgentSkillsIndexDict(TypedDict):
    schema_value: NotRequired[str]
    skills: list[AgentSkillDict]
