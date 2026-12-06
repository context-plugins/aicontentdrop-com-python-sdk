from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Live(SdkBaseModel):
    """While a research step reads its source pages live: the path of this site's own frames route for that view. Null
    once the reading is over."""

    frames_path: str


class LiveDict(TypedDict):
    frames_path: str
