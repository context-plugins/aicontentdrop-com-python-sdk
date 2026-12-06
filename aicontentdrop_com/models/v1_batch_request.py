from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .operation import Operation, OperationDict


class V1BatchRequest(SdkBaseModel):
    operations: list[Operation]
    """The operations to run, in order."""


class V1BatchRequestDict(TypedDict):
    operations: list[OperationDict]
