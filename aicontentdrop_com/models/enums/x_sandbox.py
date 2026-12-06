from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XSandbox(str, Enum):
    TRUE = "true"
    _1 = "1"

    __str__ = str.__str__


XSandboxOrStr: TypeAlias = Annotated[XSandbox | str, open_enum_validator(XSandbox)]
