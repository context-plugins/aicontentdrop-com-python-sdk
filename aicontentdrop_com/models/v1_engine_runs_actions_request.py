from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bucket_v1_engine_runs_actions_request import BucketV1EngineRunsActionsRequestOrStr


class V1EngineRunsActionsRequest(SdkBaseModel):
    artifact_id: str
    """The id of the artifact the action is for."""

    bucket: Optional[BucketV1EngineRunsActionsRequestOrStr] = UNSET
    """Which kind of artifact it is. Optional; it settles which one is meant when two kinds share an id."""

    revision: Optional[int] = UNSET
    """Optional. When given it must be the drop's current revision; without it a busy drop is read again and the action
    retried."""


class V1EngineRunsActionsRequestDict(TypedDict):
    artifact_id: str
    bucket: NotRequired[BucketV1EngineRunsActionsRequestOrStr]
    revision: NotRequired[int]
