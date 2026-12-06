from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Verdict(str, Enum):
    """``accept``: the piece stands. ``retry``: a retry with one change to the prompt was proposed. ``switch``: a retry
    on another model was proposed. ``accepted_with_notes``: a retry was wanted but not proposed, so the piece stands and
    ``offer`` says what else to try. ``unscored``: the piece was not reviewed this time."""

    ACCEPT = "accept"
    RETRY = "retry"
    SWITCH = "switch"
    ACCEPTED_WITH_NOTES = "accepted_with_notes"
    UNSCORED = "unscored"

    __str__ = str.__str__


VerdictOrStr: TypeAlias = Annotated[Verdict | str, open_enum_validator(Verdict)]
