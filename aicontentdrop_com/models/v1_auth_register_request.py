from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1AuthRegisterRequest(SdkBaseModel):
    email: EmailStr
    """The HUMAN's email address. They must be able to open it."""


class V1AuthRegisterRequestDict(TypedDict):
    email: EmailStr
