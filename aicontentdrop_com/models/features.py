from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Features(SdkBaseModel):
    reference_intake: bool
    """POST /v1/engine/analyze answers for this account. When false it is refused with 403 ``vision_unavailable``."""

    judge: bool
    """Finished pieces of this account's drops are reviewed and carry ``review``."""


class FeaturesDict(TypedDict):
    reference_intake: bool
    judge: bool
