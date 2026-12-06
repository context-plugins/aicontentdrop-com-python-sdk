from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Output(SdkBaseModel):
    project_id: str
    episode_id: str
    job_id: str
    adopted: bool


class OutputDict(TypedDict):
    project_id: str
    episode_id: str
    job_id: str
    adopted: bool
