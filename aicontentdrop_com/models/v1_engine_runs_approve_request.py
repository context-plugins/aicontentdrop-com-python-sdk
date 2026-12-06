from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.decision import Decision, DecisionOrStr


class V1EngineRunsApproveRequest(SdkBaseModel):
    task_id: UUID
    """The step waiting on a decision."""

    quote_id: str
    """The priced quote for that exact step. Refused if it is not the one on the step or its price has lapsed."""

    decision: DecisionOrStr = Decision.APPROVE
    revision: Optional[int] = UNSET
    """Optional. When given it must be the drop's current revision."""


class V1EngineRunsApproveRequestDict(TypedDict):
    task_id: UUID
    quote_id: str
    decision: NotRequired[DecisionOrStr]
    revision: NotRequired[int]
