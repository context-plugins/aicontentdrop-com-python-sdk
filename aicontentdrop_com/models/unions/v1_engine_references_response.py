from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..drop_error import DropError, DropErrorDict
from ..reference_error_model import ReferenceErrorModel, ReferenceErrorModelDict

V1EngineReferencesResponse: TypeAlias = Annotated[
    ReferenceErrorModel | DropError | Unknown, Field(union_mode="left_to_right")
]

V1EngineReferencesResponseDict: TypeAlias = ReferenceErrorModelDict | DropErrorDict
