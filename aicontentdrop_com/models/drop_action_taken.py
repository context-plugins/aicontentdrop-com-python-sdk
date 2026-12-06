from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .drop_artifact_action import DropArtifactAction, DropArtifactActionDict
from .drop_run import DropRun, DropRunDict
from .drop_task import DropTask, DropTaskDict


class DropActionTaken(SdkBaseModel):
    """The drop, the step the action added, and the action as it was offered."""

    run: DropRun
    """One drop, as every caller sees it. ``phase`` is a property of the drop, never a place to navigate to;
    ``revision`` is bumped by every write and is what a conditional write is checked against."""

    task: DropTask
    """One step of a drop. A step that can charge credits is parked in ``waiting_approval`` with ``quoteId`` set until
    it is answered; the inputs and outputs a producer saw are not part of this projection."""

    action: DropArtifactAction
    """One thing that can be done to an artifact, offered by the drop as it stands now. Send it with POST
    /v1/engine/runs/{id}/actions/{actionId}. None charges by itself: a step that costs credits is priced first and waits
    for approval like every other step."""


class DropActionTakenDict(TypedDict):
    run: DropRunDict
    task: DropTaskDict
    action: DropArtifactActionDict
