from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.status_ai_content_drop_generation_api import StatusAiContentDropGenerationApiOrStr


class GenerationJob(SdkBaseModel):
    """A submitted generation. Submit-and-poll: this is the acknowledgement, not the result. Poll GET /v1/videos/{id}
    until status is completed or failed."""

    id: str
    """Poll this id. A sandbox job is prefixed ``sandbox_``."""

    title: OptionalNullable[str] = UNSET
    status: StatusAiContentDropGenerationApiOrStr
    ai_model: OptionalNullable[str] = Field(default=UNSET, alias="aiModel")
    """Normalised model id the job was routed to."""

    credits_used: Optional[float] = Field(default=UNSET, alias="creditsUsed")
    """0 at submission. Billing is post-deduct: credits are charged only when the generation succeeds."""

    video_url: OptionalNullable[str] = Field(default=UNSET, alias="videoUrl")
    image_url: OptionalNullable[str] = Field(default=UNSET, alias="imageUrl")
    note: OptionalNullable[str] = UNSET


class GenerationJobDict(TypedDict):
    id: str
    title: NotRequired[str | None]
    status: StatusAiContentDropGenerationApiOrStr
    ai_model: NotRequired[str | None]
    credits_used: NotRequired[float]
    video_url: NotRequired[str | None]
    image_url: NotRequired[str | None]
    note: NotRequired[str | None]
