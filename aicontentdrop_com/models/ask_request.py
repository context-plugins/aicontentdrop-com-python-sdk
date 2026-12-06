from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AskRequest(SdkBaseModel):
    query: str
    """The question, in natural language"""


class AskRequestDict(TypedDict):
    query: str
