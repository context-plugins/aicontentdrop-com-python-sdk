from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Brand(SdkBaseModel):
    """What a page read learned about the product."""

    name: Optional[str] = UNSET
    value_props: Optional[list[str]] = UNSET
    cta: Optional[str] = UNSET
    tone: Optional[str] = UNSET
    product_images: Optional[int] = UNSET


class BrandDict(TypedDict):
    name: NotRequired[str]
    value_props: NotRequired[list[str]]
    cta: NotRequired[str]
    tone: NotRequired[str]
    product_images: NotRequired[int]
