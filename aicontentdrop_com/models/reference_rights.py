from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.basis import BasisOrStr


class ReferenceRights(SdkBaseModel):
    """Who holds the rights to a reference, confirmed by the caller. Required for a video; an image may carry it too."""

    model_config = ConfigDict(extra="forbid")

    basis: BasisOrStr
    """``own_work``: the caller made it. ``licensed``: the caller holds a licence for it. ``permission``: the rights
    holder agreed to this use."""

    confirmed: Literal[True] = True
    """Must be true: the caller confirms the basis."""


class ReferenceRightsDict(TypedDict):
    basis: BasisOrStr
    confirmed: Literal[True]
