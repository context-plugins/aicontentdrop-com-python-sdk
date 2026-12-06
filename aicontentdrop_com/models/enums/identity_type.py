from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityType(str, Enum):
    ANONYMOUS = "anonymous"

    __str__ = str.__str__


IdentityTypeOrStr: TypeAlias = Annotated[IdentityType | str, open_enum_validator(IdentityType)]
