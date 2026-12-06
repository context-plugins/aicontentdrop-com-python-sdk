from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDropMedia(str, Enum):
    READY = "ready"
    PENDING = "pending"
    FAILED = "failed"

    __str__ = str.__str__


StatusDropMediaOrStr: TypeAlias = Annotated[StatusDropMedia | str, open_enum_validator(StatusDropMedia)]
