from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """Where the fields came from."""

    CHIPS = "chips"
    JUDGE = "judge"
    URL = "url"
    FALLBACK = "fallback"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
