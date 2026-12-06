from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentSkill(SdkBaseModel):
    name: str
    type_: Literal["skill-md"] = Field(default="skill-md", alias="type")
    description: str
    url: str
    digest: Optional[str] = UNSET
    """sha256:… of the skill document, so a client can cache and detect changes."""


class AgentSkillDict(TypedDict):
    name: str
    type_: Literal["skill-md"]
    description: str
    url: str
    digest: NotRequired[str]
