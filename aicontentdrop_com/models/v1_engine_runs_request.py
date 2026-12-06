from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.approval_mode_v1_engine_runs_request import ApprovalModeV1EngineRunsRequestOrStr


class V1EngineRunsRequest(SdkBaseModel):
    goal: str
    """What this drop is for, e.g. a launch week of short videos for a desk lamp."""

    title: Optional[str] = UNSET
    """Optional short name. Defaults to the first words of the goal."""

    approval_mode: Optional[ApprovalModeV1EngineRunsRequestOrStr] = UNSET
    """``confirm_each``, the default and the mode this document describes: the drop stops for a decision before every
    step that charges credits. Omit it."""

    budget_credits: OptionalNullable[int] = UNSET
    """Credit ceiling for this drop; a step that would pass it stops instead, and approving cannot lift it."""

    canvas_id: Optional[str] = UNSET
    """Optional: one of your boards for the drop to work on. What the drop lays out goes on that board. A board that is
    not yours, or does not exist, is refused with 404 CANVAS_NOT_FOUND before any drop is opened."""


class V1EngineRunsRequestDict(TypedDict):
    goal: str
    title: NotRequired[str]
    approval_mode: NotRequired[ApprovalModeV1EngineRunsRequestOrStr]
    budget_credits: NotRequired[int | None]
    canvas_id: NotRequired[str]
