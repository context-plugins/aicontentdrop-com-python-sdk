from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Rubric(SdkBaseModel):
    """Each row scored 0 (fails), 1 (partly) or 2 (holds)."""

    identity: Optional[int] = UNSET
    """The cast looks as planned, and the same from frame to frame."""

    look: Optional[int] = UNSET
    """The visual style and palette hold."""

    readable_action: Optional[int] = Field(default=UNSET, alias="readableAction")
    """The planned action can be read."""

    stability: Optional[int] = UNSET
    """No warping, flicker or melted detail."""

    cuts_land: Optional[int] = Field(default=UNSET, alias="cutsLand")
    """Cuts and timing fall where the plan says."""

    usable_seconds: Optional[int] = Field(default=UNSET, alias="usableSeconds")
    """How much of the running time is usable as it is."""


class RubricDict(TypedDict):
    identity: NotRequired[int]
    look: NotRequired[int]
    readable_action: NotRequired[int]
    stability: NotRequired[int]
    cuts_land: NotRequired[int]
    usable_seconds: NotRequired[int]
