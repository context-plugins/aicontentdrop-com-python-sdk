from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Bucket(str, Enum):
    """Which bucket of this drop's artifacts the ids live in."""

    BRIEF = "brief"
    VIDEOS = "videos"
    IMAGES = "images"
    ADS = "ads"
    RESEARCH = "research"
    CONCEPTS = "concepts"
    STORYBOARDS = "storyboards"
    BOARDS = "boards"
    QUOTES = "quotes"

    __str__ = str.__str__


BucketOrStr: TypeAlias = Annotated[Bucket | str, open_enum_validator(Bucket)]
