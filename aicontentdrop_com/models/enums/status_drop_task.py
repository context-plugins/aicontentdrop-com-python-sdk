from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDropTask(str, Enum):
    QUEUED = "queued"
    LEASED = "leased"
    RUNNING = "running"
    WAITING_APPROVAL = "waiting_approval"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusDropTaskOrStr: TypeAlias = Annotated[StatusDropTask | str, open_enum_validator(StatusDropTask)]
