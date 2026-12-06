from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Model(SdkBaseModel):
    id: str
    """Model ID to pass to the generation endpoints"""

    name: str
    credits: float
    """Flat credit cost per generation"""


class ModelDict(TypedDict):
    id: str
    name: str
    credits: float
