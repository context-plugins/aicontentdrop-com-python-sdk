from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drop_run import DropRun, DropRunDict
from .drop_task import DropTask, DropTaskDict
from .enums.code_briefunsupported import CodeBriefunsupportedOrStr
from .enums.required import RequiredOrStr


class DropErrorError(SdkBaseModel):
    """The engine's own refusal envelope, on every status it answers itself, 500 included. ``code`` is what an agent
    branches on; ``error`` is the sentence a person reads. Distinct from the ``{"error":{"code","message"}}`` envelope
    the rest of /v1 uses, which is also what an account that is not enabled for drops gets back."""

    code: CodeBriefunsupportedOrStr
    """The machine-readable reason."""

    error: str
    """What went wrong, in plain words."""

    details: Optional[list[dict[str, Any]]] = UNSET
    """Field-level issues, when the body failed validation."""

    reasons: Optional[list[str]] = UNSET
    """Why a brief cannot be served as asked."""

    run: Optional[DropRun] = UNSET
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""

    run_id: Optional[UUID] = UNSET
    """On ``TURN_FAILED`` and ``ENGINE_UNAVAILABLE`` from POST /v1/engine/chat: the drop the message went to."""

    task: Optional[DropTask] = UNSET
    """One step of a drop. A step that can charge credits is parked in ``waiting_approval`` with ``quoteId`` set until
    it is answered; the inputs and outputs a producer saw are not part of this projection."""

    reset_at: Optional[RFC3339DateTime] = UNSET
    """Only on ``DAILY_LIMIT``: when this account's count for the day opens again."""

    message: Optional[str] = UNSET
    """Only on ``PLAN_REQUIRED``: the same sentence as ``error``."""

    required: Optional[RequiredOrStr] = UNSET
    """Only on ``PLAN_REQUIRED``: the lowest plan that may start drops."""


class DropErrorErrorDict(TypedDict):
    code: CodeBriefunsupportedOrStr
    error: str
    details: NotRequired[list[dict[str, Any]]]
    reasons: NotRequired[list[str]]
    run: NotRequired[DropRunDict]
    run_id: NotRequired[UUID]
    task: NotRequired[DropTaskDict]
    reset_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
    required: NotRequired[RequiredOrStr]
