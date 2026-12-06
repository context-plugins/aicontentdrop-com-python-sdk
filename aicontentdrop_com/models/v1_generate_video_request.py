from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_ref import ImageRef, ImageRefDict


class V1GenerateVideoRequest(SdkBaseModel):
    prompt: str
    """What to generate, in natural language"""

    ai_model: Optional[str] = Field(default=UNSET, alias="aiModel")
    """Model ID from /v1/models (e.g. kling_3_0). Omit to let the platform choose."""

    duration: float = 5.0
    """Clip length in seconds (model-dependent caps apply)"""

    aspect_ratio: str = Field(default="16:9", alias="aspectRatio")
    """16:9, 9:16, or 1:1"""

    style: str = "cinematic"
    negative_prompt: Optional[str] = Field(default=UNSET, alias="negativePrompt")
    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """Optional image-to-video conditioning; must be a public https:// URL"""

    image_refs: Optional[list[ImageRef]] = Field(default=UNSET, alias="imageRefs")
    """Multi-image references for models that support them"""

    end_frame_url: Optional[str] = Field(default=UNSET, alias="endFrameUrl")
    """Convenience for a last_frame reference"""

    quality: Optional[str] = UNSET
    resolution: Optional[str] = UNSET
    mode: Optional[str] = UNSET


class V1GenerateVideoRequestDict(TypedDict):
    prompt: str
    ai_model: NotRequired[str]
    duration: NotRequired[float]
    aspect_ratio: NotRequired[str]
    style: NotRequired[str]
    negative_prompt: NotRequired[str]
    image_url: NotRequired[str]
    image_refs: NotRequired[list[ImageRefDict]]
    end_frame_url: NotRequired[str]
    quality: NotRequired[str]
    resolution: NotRequired[str]
    mode: NotRequired[str]
