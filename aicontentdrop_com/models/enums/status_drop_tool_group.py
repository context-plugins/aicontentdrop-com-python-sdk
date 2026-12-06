from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDropToolGroup(str, Enum):
    RUNNING = "running"
    COMPLETE = "complete"
    FAILED = "failed"

    __str__ = str.__str__


StatusDropToolGroupOrStr: TypeAlias = Annotated[StatusDropToolGroup | str, open_enum_validator(StatusDropToolGroup)]
