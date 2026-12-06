from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..error import Error, ErrorDict
from ..reference_error_model import ReferenceErrorModel, ReferenceErrorModelDict

V1EngineReferencesResponseCreateReference: TypeAlias = Annotated[
    ReferenceErrorModel | Error | Unknown, Field(union_mode="left_to_right")
]

V1EngineReferencesResponseCreateReferenceDict: TypeAlias = ReferenceErrorModelDict | ErrorDict
