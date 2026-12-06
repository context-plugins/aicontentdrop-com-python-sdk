from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalModeV1EngineChatRequest(str, Enum):
    """Sets the mode when this call starts a new drop; ignored on an existing one. ``confirm_each``, the mode this
    document describes, stops for a decision before every step that charges credits; omit it to get it."""

    CONFIRM_EACH = "confirm_each"

    __str__ = str.__str__


ApprovalModeV1EngineChatRequestOrStr: TypeAlias = Annotated[
    ApprovalModeV1EngineChatRequest | str, open_enum_validator(ApprovalModeV1EngineChatRequest)
]
