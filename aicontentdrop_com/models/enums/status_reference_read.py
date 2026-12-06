from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReferenceRead(str, Enum):
    """``analyzing`` while it is being read, ``ready`` once the words are in, ``failed`` when the reading did not finish
    (``error_message`` says why). A reading in the background reaches ``ready`` or ``failed`` by itself."""

    ANALYZING = "analyzing"
    READY = "ready"
    FAILED = "failed"

    __str__ = str.__str__


StatusReferenceReadOrStr: TypeAlias = Annotated[StatusReferenceRead | str, open_enum_validator(StatusReferenceRead)]
