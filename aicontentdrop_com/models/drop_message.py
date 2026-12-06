from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_tool_group import DropToolGroup, DropToolGroupDict
from .enums.role import RoleOrStr


class DropMessage(SdkBaseModel):
    """One line of the drop's transcript. ``trace`` carries the narration groups recorded against that line."""

    id: str
    run_id: UUID = Field(alias="runId")
    role: RoleOrStr
    content: str
    trace: Optional[list[DropToolGroup]] = UNSET
    created_at: RFC3339DateTime = Field(alias="createdAt")


class DropMessageDict(TypedDict):
    id: str
    run_id: UUID
    role: RoleOrStr
    content: str
    trace: NotRequired[list[DropToolGroupDict]]
    created_at: RFC3339DateTime
