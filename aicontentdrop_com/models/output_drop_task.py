from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OutputDropTask(SdkBaseModel):
    recreate_id: UUID
    adopted: bool


class OutputDropTaskDict(TypedDict):
    recreate_id: UUID
    adopted: bool
