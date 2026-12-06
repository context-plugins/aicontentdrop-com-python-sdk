from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.behavior import BehaviorOrStr


class DropArtifactAction(SdkBaseModel):
    """One thing that can be done to an artifact, offered by the drop as it stands now. Send it with POST
    /v1/engine/runs/{id}/actions/{actionId}. None charges by itself: a step that costs credits is priced first and waits
    for approval like every other step."""

    id: str
    """The ``actionId`` to send, e.g. ``try-model-…`` to make a finished piece again on another model."""

    label: str
    """What a person reads on the control."""

    credit_label: str = Field(alias="creditLabel")
    """What it costs, in words, before it is priced."""

    behavior: BehaviorOrStr
    """``queue`` adds a step, ``edit_brief`` changes the brief and lays the board out again, ``requeue`` makes an
    existing piece again."""


class DropArtifactActionDict(TypedDict):
    id: str
    label: str
    credit_label: str
    behavior: BehaviorOrStr
