from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalModeV1EngineRunsRequestUpdateDrop(str, Enum):
    """``confirm_each``, the mode this document describes: the drop stops for a decision before every step that charges
    credits."""

    CONFIRM_EACH = "confirm_each"

    __str__ = str.__str__


ApprovalModeV1EngineRunsRequestUpdateDropOrStr: TypeAlias = Annotated[
    ApprovalModeV1EngineRunsRequestUpdateDrop | str, open_enum_validator(ApprovalModeV1EngineRunsRequestUpdateDrop)
]
