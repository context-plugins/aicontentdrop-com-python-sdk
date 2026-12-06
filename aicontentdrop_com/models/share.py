from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Share(SdkBaseModel):
    token: str
    """43 characters of base64url randomness. The token is the only authorisation on the public page."""

    path: str
    """Path on this site, so the caller composes the origin it is already on."""


class ShareDict(TypedDict):
    token: str
    path: str
