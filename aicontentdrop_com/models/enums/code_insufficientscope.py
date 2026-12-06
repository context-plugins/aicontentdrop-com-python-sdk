from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInsufficientscope(str, Enum):
    """Only on ``insufficient_scope``: the engine's own code for the same refusal."""

    INSUFFICIENT_SCOPE = "INSUFFICIENT_SCOPE"

    __str__ = str.__str__


CodeInsufficientscopeOrStr: TypeAlias = Annotated[
    CodeInsufficientscope | str, open_enum_validator(CodeInsufficientscope)
]
