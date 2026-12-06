from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..drop_error import DropError, DropErrorDict
from ..error import Error, ErrorDict

V1EngineRunsProposeResponse: TypeAlias = Annotated[DropError | Error | Unknown, Field(union_mode="left_to_right")]

V1EngineRunsProposeResponseDict: TypeAlias = DropErrorDict | ErrorDict
