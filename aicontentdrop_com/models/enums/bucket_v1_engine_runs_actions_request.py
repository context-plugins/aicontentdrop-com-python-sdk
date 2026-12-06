from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BucketV1EngineRunsActionsRequest(str, Enum):
    """Which kind of artifact it is. Optional; it settles which one is meant when two kinds share an id."""

    RESEARCH = "research"
    CONCEPTS = "concepts"
    STORYBOARDS = "storyboards"
    IMAGES = "images"
    VIDEOS = "videos"
    ADS = "ads"

    __str__ = str.__str__


BucketV1EngineRunsActionsRequestOrStr: TypeAlias = Annotated[
    BucketV1EngineRunsActionsRequest | str, open_enum_validator(BucketV1EngineRunsActionsRequest)
]
