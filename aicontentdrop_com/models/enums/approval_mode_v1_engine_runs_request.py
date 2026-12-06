from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalModeV1EngineRunsRequest(str, Enum):
    """``confirm_each``, the default and the mode this document describes: the drop stops for a decision before every
    step that charges credits. Omit it."""

    CONFIRM_EACH = "confirm_each"

    __str__ = str.__str__


ApprovalModeV1EngineRunsRequestOrStr: TypeAlias = Annotated[
    ApprovalModeV1EngineRunsRequest | str, open_enum_validator(ApprovalModeV1EngineRunsRequest)
]
