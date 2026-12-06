from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind import KindOrStr


class Reference(SdkBaseModel):
    """Where the material comes from. ``upload`` carries its url (for a reference read by POST /v1/engine/analyze, the
    ``reference_url`` it answered) and ``template`` its template id; a reference missing either is not one."""

    kind: KindOrStr
    url: Optional[str] = UNSET
    template_id: Optional[str] = UNSET


class ReferenceDict(TypedDict):
    kind: KindOrStr
    url: NotRequired[str]
    template_id: NotRequired[str]
