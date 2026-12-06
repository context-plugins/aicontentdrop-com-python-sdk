from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .brand_proposal import BrandProposal, BrandProposalDict
from .drop_brief import DropBrief, DropBriefDict


class Proposal(SdkBaseModel):
    source: Literal["url"] = "url"
    url: str
    brief: DropBrief
    """What is being made, for what, how long, on which recipe. Every field is optional: a brief is filled in as it is
    settled. ``reference_class`` and ``reference_facts`` are settings, not questions: send the ``facts`` POST
    /v1/engine/analyze answered to skip the drop's own reading step, which otherwise copies that reading, or waits for
    it while a long clip is still being read; send a class to choose it yourself."""

    confidence: dict[str, float]
    """Field name to a number between 0 and 1."""

    brand: Optional[BrandProposal] = UNSET
    screenshot_url: Optional[str] = UNSET
    """The captured page on this application's own storage."""

    note: Optional[str] = UNSET
    """One sentence when a field was dropped rather than proposed."""


class ProposalDict(TypedDict):
    source: Literal["url"]
    url: str
    brief: DropBriefDict
    confidence: dict[str, float]
    brand: NotRequired[BrandProposalDict]
    screenshot_url: NotRequired[str]
    note: NotRequired[str]
