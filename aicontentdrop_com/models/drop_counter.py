from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bucket import BucketOrStr
from .enums.word import WordOrStr


class DropCounter(SdkBaseModel):
    """One counted word and the rows behind it. The count is the length of ``ids`` — never a scaled, rounded or borrowed
    figure — so a caller can drill straight through to what was counted."""

    word: WordOrStr
    """``formats`` counts the proven ad formats ranked against the brief; ``analysed`` never means watched, so read
    ``coverage`` beside it."""

    count: int
    """The number of ids below."""

    label: str
    """What was counted, in the words a person reads."""

    coverage: Optional[str] = UNSET
    """How it was measured, when the word alone would overstate it."""

    bucket: BucketOrStr
    """Which bucket of this drop's artifacts the ids live in."""

    ids: list[str]


class DropCounterDict(TypedDict):
    word: WordOrStr
    count: int
    label: str
    coverage: NotRequired[str]
    bucket: BucketOrStr
    ids: list[str]
