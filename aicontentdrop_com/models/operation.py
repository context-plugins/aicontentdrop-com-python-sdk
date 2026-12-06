from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Operation(SdkBaseModel):
    id: Optional[str] = UNSET
    """Your label for this operation, echoed in the result. Defaults to the array index."""

    method: Literal["GET"] = "GET"
    """Only GET is accepted."""

    path: str
    """A read path: /v1/models or /v1/models/{id}/cost, with an optional query string."""


class OperationDict(TypedDict):
    id: NotRequired[str]
    method: Literal["GET"]
    path: str
