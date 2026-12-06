from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindDropResearchArtifact(str, Enum):
    """Absent means an ad the search returned."""

    AD = "ad"
    FORMAT = "format"

    __str__ = str.__str__


KindDropResearchArtifactOrStr: TypeAlias = Annotated[
    KindDropResearchArtifact | str, open_enum_validator(KindDropResearchArtifact)
]
