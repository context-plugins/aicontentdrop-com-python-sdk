from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.kind_drop_task import KindDropTaskOrStr
from .enums.phase import PhaseOrStr
from .enums.status_drop_task import StatusDropTaskOrStr
from .unions.output_drop_task_one_of import OutputDropTaskOneOf, OutputDropTaskOneOfDict


class DropTask(SdkBaseModel):
    """One step of a drop. A step that can charge credits is parked in ``waiting_approval`` with ``quoteId`` set until
    it is answered; the inputs and outputs a producer saw are not part of this projection."""

    id: UUID
    run_id: UUID = Field(alias="runId")
    kind: KindDropTaskOrStr
    phase: PhaseOrStr
    status: StatusDropTaskOrStr
    quote_id: str | None = Field(alias="quoteId")
    credits_used: float = Field(alias="creditsUsed")
    error: str | None
    started: bool
    """Whether the step began: it started running, or a job exists for it. A submitted render can read ``queued``
    between checks; this stays true."""

    waiting_for_credential: bool = Field(alias="waitingForCredential")
    """Parked until its owner comes back with a credential that may spend. A key without the ``generations:create``
    scope cannot move it; read the drop with one that can, or from the website."""

    retry_of: Optional[str] = UNSET
    """Only on a retry a review proposed: the id of the step whose piece it makes again. It waits for approval with its
    own quote like any other step."""

    output: Optional[OutputDropTaskOneOf] = UNSET
    """Only on an episode step (``produce.drama``) or a recreation step (``analyze.reference``, ``plan.shotlist``,
    ``produce.recreate``): which project or recreation it works on, and whether the step adopted one it found. No other
    step carries an output."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    updated_at: RFC3339DateTime = Field(alias="updatedAt")


class DropTaskDict(TypedDict):
    id: UUID
    run_id: UUID
    kind: KindDropTaskOrStr
    phase: PhaseOrStr
    status: StatusDropTaskOrStr
    quote_id: str | None
    credits_used: float
    error: str | None
    started: bool
    waiting_for_credential: bool
    retry_of: NotRequired[str]
    output: NotRequired[OutputDropTaskOneOfDict]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
