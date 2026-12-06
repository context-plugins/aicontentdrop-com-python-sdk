from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApprovalMode(str, Enum):
    """``confirm_each``: the drop stops for a decision before every step that would charge credits. ``autonomous``: its
    owner set it to start priced steps that fit ``budgetCredits`` without asking each time."""

    CONFIRM_EACH = "confirm_each"
    AUTONOMOUS = "autonomous"

    __str__ = str.__str__


ApprovalModeOrStr: TypeAlias = Annotated[ApprovalMode | str, open_enum_validator(ApprovalMode)]
