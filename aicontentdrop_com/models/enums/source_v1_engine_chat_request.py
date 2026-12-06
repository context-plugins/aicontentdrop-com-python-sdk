from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceV1EngineChatRequest(str, Enum):
    """Which surface opened the drop. Provenance only; nothing branches on it."""

    URL = "url"
    EMBED_VIDEO_STUDIO = "embed:video-studio"
    EMBED_IMAGES = "embed:images"
    EMBED_MARKETPLACE = "embed:marketplace"

    __str__ = str.__str__


SourceV1EngineChatRequestOrStr: TypeAlias = Annotated[
    SourceV1EngineChatRequest | str, open_enum_validator(SourceV1EngineChatRequest)
]
