from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Word(str, Enum):
    """``formats`` counts the proven ad formats ranked against the brief; ``analysed`` never means watched, so read
    ``coverage`` beside it."""

    RETRIEVED = "retrieved"
    ANALYSED = "analysed"
    FORMATS = "formats"
    SELECTED = "selected"
    GENERATED = "generated"
    CHECKED = "checked"

    __str__ = str.__str__


WordOrStr: TypeAlias = Annotated[Word | str, open_enum_validator(Word)]
