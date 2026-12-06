from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceDropQuestionsArtifact(str, Enum):
    """``intake`` when the brief itself was unsettled; ``turn`` when a planning turn asked."""

    TURN = "turn"
    INTAKE = "intake"

    __str__ = str.__str__


SourceDropQuestionsArtifactOrStr: TypeAlias = Annotated[
    SourceDropQuestionsArtifact | str, open_enum_validator(SourceDropQuestionsArtifact)
]
