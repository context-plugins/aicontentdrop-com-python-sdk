from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1GenerateImageRequest(SdkBaseModel):
    prompt: str
    model: Optional[str] = UNSET
    """Image model ID from /v1/models?type=image"""

    negative_prompt: Optional[str] = Field(default=UNSET, alias="negativePrompt")
    image_size: Optional[str] = Field(default=UNSET, alias="imageSize")
    width: Optional[int] = UNSET
    height: Optional[int] = UNSET
    seed: Optional[int] = UNSET
    steps: Optional[int] = UNSET
    output_format: Optional[str] = Field(default=UNSET, alias="outputFormat")
    image_url: Optional[str] = Field(default=UNSET, alias="imageUrl")
    """Source image for image-to-image models"""

    image_urls: Optional[list[str]] = Field(default=UNSET, alias="imageUrls")


class V1GenerateImageRequestDict(TypedDict):
    prompt: str
    model: NotRequired[str]
    negative_prompt: NotRequired[str]
    image_size: NotRequired[str]
    width: NotRequired[int]
    height: NotRequired[int]
    seed: NotRequired[int]
    steps: NotRequired[int]
    output_format: NotRequired[str]
    image_url: NotRequired[str]
    image_urls: NotRequired[list[str]]
