from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access import Access, AccessDict
from .drop_lane import DropLane, DropLaneDict
from .features import Features, FeaturesDict


class DropLanes(SdkBaseModel):
    """Every recipe a drop can follow, whether this account may start drops, and which optional parts are on for it.
    Reading it grants nothing: every write checks again."""

    lanes: list[DropLane]
    access: Access
    features: Features


class DropLanesDict(TypedDict):
    lanes: list[DropLaneDict]
    access: AccessDict
    features: FeaturesDict
