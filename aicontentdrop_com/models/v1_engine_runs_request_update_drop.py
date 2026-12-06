from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.approval_mode_v1_engine_runs_request_update_drop import ApprovalModeV1EngineRunsRequestUpdateDropOrStr


class V1EngineRunsRequestUpdateDrop(SdkBaseModel):
    revision: int
    """The revision this write expects. A stale one is answered 409 REVISION_CONFLICT."""

    title: Optional[str] = UNSET
    approval_mode: Optional[ApprovalModeV1EngineRunsRequestUpdateDropOrStr] = UNSET
    """``confirm_each``, the mode this document describes: the drop stops for a decision before every step that charges
    credits."""

    budget_credits: OptionalNullable[int] = UNSET
    """Null removes the ceiling."""


class V1EngineRunsRequestUpdateDropDict(TypedDict):
    revision: int
    title: NotRequired[str]
    approval_mode: NotRequired[ApprovalModeV1EngineRunsRequestUpdateDropOrStr]
    budget_credits: NotRequired[int | None]
