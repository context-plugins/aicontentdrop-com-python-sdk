from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Goal(str, Enum):
    VIRAL = "viral"
    SALES = "sales"
    SOCIAL = "social"

    __str__ = str.__str__


GoalOrStr: TypeAlias = Annotated[Goal | str, open_enum_validator(Goal)]
