from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .model import Model, ModelDict


class V1ModelsResponse(SdkBaseModel):
    type_: TypeOrStr = Field(alias="type")
    count: int
    note: Optional[str] = UNSET
    models: list[Model]


class V1ModelsResponseDict(TypedDict):
    type_: TypeOrStr
    count: int
    note: NotRequired[str]
    models: list[ModelDict]
