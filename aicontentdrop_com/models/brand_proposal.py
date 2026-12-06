from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrandProposal(SdkBaseModel):
    name: Optional[str] = UNSET
    value_props: Optional[list[str]] = UNSET
    cta: Optional[str] = UNSET
    tone: Optional[str] = UNSET


class BrandProposalDict(TypedDict):
    name: NotRequired[str]
    value_props: NotRequired[list[str]]
    cta: NotRequired[str]
    tone: NotRequired[str]
