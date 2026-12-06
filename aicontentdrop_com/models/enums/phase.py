from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Phase(str, Enum):
    INTAKE = "intake"
    RESEARCH = "research"
    CONCEPT = "concept"
    PLAN = "plan"
    PRODUCE = "produce"
    ASSEMBLE = "assemble"
    DISTRIBUTE = "distribute"
    DONE = "done"

    __str__ = str.__str__


PhaseOrStr: TypeAlias = Annotated[Phase | str, open_enum_validator(Phase)]
