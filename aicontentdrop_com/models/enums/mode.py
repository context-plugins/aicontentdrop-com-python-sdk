from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """Recorded when the drop is created and never read from the wire again."""

    PROPOSAL = "proposal"
    PRODUCE = "produce"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
