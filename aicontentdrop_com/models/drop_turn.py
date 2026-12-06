from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drop_entities import DropEntities, DropEntitiesDict
from .drop_pending_approval import DropPendingApproval, DropPendingApprovalDict
from .drop_question import DropQuestion, DropQuestionDict
from .enums.phase import PhaseOrStr
from .enums.status import StatusOrStr


class DropTurn(SdkBaseModel):
    """One settled turn: what the drop said, everything it has made, and the decision it is now waiting on, if any."""

    run_id: UUID
    phase: PhaseOrStr
    status: StatusOrStr
    answer: str
    """What the drop said back. Empty when the turn outlived its window and was answered 202."""

    artifacts: DropEntities
    """Everything a drop has made, keyed by kind and then by id. An artifact enters once and is referenced afterwards,
    so ids stay stable for the life of the drop. Instructions sent to a producer, internal model ids and job references
    are not part of this projection and never appear."""

    pending_approval: Optional[DropPendingApproval] = UNSET
    """The decision a drop is waiting on. Pass ``task_id`` and ``quote_id`` back exactly as given to POST
    /v1/engine/runs/{id}/approve. The quote fixes the credit ceiling for that one step and lapses at ``expires_at``;
    once it lapses the engine prices the step again by itself, and ``quote_id`` is null until the new price lands."""

    questions: Optional[list[DropQuestion]] = UNSET
    """Present when the drop needs the brief settled before it plans."""

    next_step: str
    """What to do next, in plain words, so a caller never has to infer it from the status."""


class DropTurnDict(TypedDict):
    run_id: UUID
    phase: PhaseOrStr
    status: StatusOrStr
    answer: str
    artifacts: DropEntitiesDict
    pending_approval: NotRequired[DropPendingApprovalDict]
    questions: NotRequired[list[DropQuestionDict]]
    next_step: str
