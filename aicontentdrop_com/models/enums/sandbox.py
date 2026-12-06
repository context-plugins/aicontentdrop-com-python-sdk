from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sandbox(str, Enum):
    TRUE = "true"

    __str__ = str.__str__


SandboxOrStr: TypeAlias = Annotated[Sandbox | str, open_enum_validator(Sandbox)]
