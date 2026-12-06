from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generation_job import GenerationJob, GenerationJobDict


class GenerationAccepted(SdkBaseModel):
    """202 from either generation endpoint. ``video`` carries the job for images too — one shape across both so a client
    needs one parser."""

    sandbox: Optional[bool] = UNSET
    """true when X-Sandbox: true was sent. Nothing was generated and no credits were spent."""

    video: GenerationJob
    """A submitted generation. Submit-and-poll: this is the acknowledgement, not the result. Poll GET /v1/videos/{id}
    until status is completed or failed."""


class GenerationAcceptedDict(TypedDict):
    sandbox: NotRequired[bool]
    video: GenerationJobDict
