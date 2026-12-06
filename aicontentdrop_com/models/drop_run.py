from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_counter import DropCounter, DropCounterDict
from .drop_entities import DropEntities, DropEntitiesDict
from .enums.approval_mode import ApprovalModeOrStr
from .enums.lane_drop_run import LaneDropRunOrStr
from .enums.phase import PhaseOrStr
from .enums.status import StatusOrStr


class DropRun(SdkBaseModel):
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""

    id: UUID
    title: str
    goal: str
    phase: PhaseOrStr
    status: StatusOrStr
    lane: LaneDropRunOrStr | None
    """Which recipe this drop follows. Null while the lane is still a question."""

    approval_mode: ApprovalModeOrStr = Field(alias="approvalMode")
    """``confirm_each``: the drop stops for a decision before every step that would charge credits. ``autonomous``: its
    owner set it to start priced steps that fit ``budgetCredits`` without asking each time."""

    budget_credits: int | None = Field(alias="budgetCredits")
    """The credit ceiling for the whole drop, or null for none. Approving a step cannot lift it."""

    credits_quoted: float = Field(alias="creditsQuoted")
    credits_spent: float = Field(alias="creditsSpent")
    """Credits charged so far. Work that failed charges nothing."""

    revision: int
    canvas_id: str | None = Field(alias="canvasId")
    """The board this drop builds its artifacts on, once it has one."""

    error: str | None
    entities: DropEntities
    """Everything a drop has made, keyed by kind and then by id. An artifact enters once and is referenced afterwards,
    so ids stay stable for the life of the drop. Instructions sent to a producer, internal model ids and job references
    are not part of this projection and never appear."""

    counters: list[DropCounter]
    shared: bool
    """Whether this drop currently has a share link. The address itself is returned only to the POST that minted it."""

    turn_in_progress: bool = Field(alias="turnInProgress")
    """A message's turn is still being planned or committed on this drop. ``status`` says what the drop was before that
    turn; while this is true, wait and read again instead of sending the message again."""

    credits_in_doubt: Optional[float] = Field(default=UNSET, alias="creditsInDoubt")
    """Only on GET /v1/engine/runs/{id}: credits approved for steps that made a try with nothing to show for it. Whether
    that try was charged cannot be known yet, so they stay counted against the drop's credit limit."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    updated_at: RFC3339DateTime = Field(alias="updatedAt")


class DropRunDict(TypedDict):
    id: UUID
    title: str
    goal: str
    phase: PhaseOrStr
    status: StatusOrStr
    lane: LaneDropRunOrStr | None
    approval_mode: ApprovalModeOrStr
    budget_credits: int | None
    credits_quoted: float
    credits_spent: float
    revision: int
    canvas_id: str | None
    error: str | None
    entities: DropEntitiesDict
    counters: list[DropCounterDict]
    shared: bool
    turn_in_progress: bool
    credits_in_doubt: NotRequired[float]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
