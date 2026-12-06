from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drop_brief import DropBrief, DropBriefDict
from .enums.approval_mode_v1_engine_chat_request import ApprovalModeV1EngineChatRequestOrStr
from .enums.mode import ModeOrStr
from .enums.source_v1_engine_chat_request import SourceV1EngineChatRequestOrStr
from .enums.thinking_mode import ThinkingModeOrStr


class V1EngineChatRequest(SdkBaseModel):
    run_id: Optional[UUID] = UNSET
    """The drop to continue. Omit to start a new one from this message."""

    message: str
    """What you want next, in words."""

    thinking_mode: Optional[ThinkingModeOrStr] = UNSET
    """How much effort to spend planning the turn. Depth only — it changes no capability."""

    approval_mode: Optional[ApprovalModeV1EngineChatRequestOrStr] = UNSET
    """Sets the mode when this call starts a new drop; ignored on an existing one. ``confirm_each``, the mode this
    document describes, stops for a decision before every step that charges credits; omit it to get it."""

    budget_credits: Optional[int] = UNSET
    """Sets the credit ceiling when this call starts a new drop. A step that would pass it stops, and approving cannot
    lift it."""

    attachments: Optional[list[str]] = UNSET
    """Public https URLs of images or clips to work from, at most 8."""

    brief: Optional[DropBrief] = UNSET
    """What is being made, for what, how long, on which recipe. Every field is optional: a brief is filled in as it is
    settled. ``reference_class`` and ``reference_facts`` are settings, not questions: send the ``facts`` POST
    /v1/engine/analyze answered to skip the drop's own reading step, which otherwise copies that reading, or waits for
    it while a long clip is still being read; send a class to choose it yourself."""

    mode: Optional[ModeOrStr] = UNSET
    """Recorded when the drop is created and never read from the wire again."""

    source: Optional[SourceV1EngineChatRequestOrStr] = UNSET
    """Which surface opened the drop. Provenance only; nothing branches on it."""


class V1EngineChatRequestDict(TypedDict):
    run_id: NotRequired[UUID]
    message: str
    thinking_mode: NotRequired[ThinkingModeOrStr]
    approval_mode: NotRequired[ApprovalModeV1EngineChatRequestOrStr]
    budget_credits: NotRequired[int]
    attachments: NotRequired[list[str]]
    brief: NotRequired[DropBriefDict]
    mode: NotRequired[ModeOrStr]
    source: NotRequired[SourceV1EngineChatRequestOrStr]
