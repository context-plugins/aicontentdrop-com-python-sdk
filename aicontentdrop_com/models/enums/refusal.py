from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Refusal(str, Enum):
    """A refusal approving cannot lift: ``over_budget`` (the step would pass the drop's credit limit; raise it with
    PATCH budget_credits) or ``no_limit`` (the drop goes ahead on its own with no limit set)."""

    OVER_BUDGET = "over_budget"
    NO_LIMIT = "no_limit"

    __str__ = str.__str__


RefusalOrStr: TypeAlias = Annotated[Refusal | str, open_enum_validator(Refusal)]
