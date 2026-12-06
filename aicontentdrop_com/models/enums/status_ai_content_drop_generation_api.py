from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAiContentDropGenerationApi(str, Enum):
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"
    TIMEOUT = "timeout"

    __str__ = str.__str__


StatusAiContentDropGenerationApiOrStr: TypeAlias = Annotated[
    StatusAiContentDropGenerationApi | str, open_enum_validator(StatusAiContentDropGenerationApi)
]
