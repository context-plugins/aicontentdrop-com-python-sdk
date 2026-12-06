from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindDropTask(str, Enum):
    RESEARCH_ADS = "research.ads"
    RESEARCH_DECODE = "research.decode"
    CONCEPT_ANGLES = "concept.angles"
    PLAN_STORYBOARD = "plan.storyboard"
    PLAN_BOARD = "plan.board"
    PRODUCE_VIDEO = "produce.video"
    PRODUCE_IMAGE = "produce.image"
    PRODUCE_AD = "produce.ad"
    PRODUCE_UGC = "produce.ugc"
    PRODUCE_AVATAR = "produce.avatar"
    ASSEMBLE_TIMELINE = "assemble.timeline"
    DISTRIBUTE_SCHEDULE = "distribute.schedule"
    PRODUCE_DRAMA = "produce.drama"
    ANALYZE_REFERENCE = "analyze.reference"
    PLAN_SHOTLIST = "plan.shotlist"
    PRODUCE_RECREATE = "produce.recreate"

    __str__ = str.__str__


KindDropTaskOrStr: TypeAlias = Annotated[KindDropTask | str, open_enum_validator(KindDropTask)]
