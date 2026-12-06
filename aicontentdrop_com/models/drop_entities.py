from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .drop_board_artifact import DropBoardArtifact, DropBoardArtifactDict
from .drop_brief_artifact import DropBriefArtifact, DropBriefArtifactDict
from .drop_concept_artifact import DropConceptArtifact, DropConceptArtifactDict
from .drop_media_artifact import DropMediaArtifact, DropMediaArtifactDict
from .drop_questions_artifact import DropQuestionsArtifact, DropQuestionsArtifactDict
from .drop_quote import DropQuote, DropQuoteDict
from .drop_research_artifact import DropResearchArtifact, DropResearchArtifactDict
from .drop_storyboard_artifact import DropStoryboardArtifact, DropStoryboardArtifactDict


class DropEntities(SdkBaseModel):
    """Everything a drop has made, keyed by kind and then by id. An artifact enters once and is referenced afterwards,
    so ids stay stable for the life of the drop. Instructions sent to a producer, internal model ids and job references
    are not part of this projection and never appear."""

    brief: Optional[dict[str, DropBriefArtifact]] = UNSET
    """The settled brief, at ``current``: what is being made, for what, how long, on which recipe, and what a reference
    showed."""

    videos: Optional[dict[str, DropMediaArtifact]] = UNSET
    images: Optional[dict[str, DropMediaArtifact]] = UNSET
    ads: Optional[dict[str, DropMediaArtifact]] = UNSET
    research: Optional[dict[str, DropResearchArtifact]] = UNSET
    """Research rows read for this drop."""

    concepts: Optional[dict[str, DropConceptArtifact]] = UNSET
    """Angles, each bound to the research ids it rests on."""

    storyboards: Optional[dict[str, DropStoryboardArtifact]] = UNSET
    boards: Optional[dict[str, DropBoardArtifact]] = UNSET
    """The board this drop builds on, with its link."""

    quotes: Optional[dict[str, DropQuote]] = UNSET
    questions: Optional[dict[str, DropQuestionsArtifact]] = UNSET
    """The questions the drop is waiting on, at ``current``, while it has any."""


class DropEntitiesDict(TypedDict):
    brief: NotRequired[dict[str, DropBriefArtifactDict]]
    videos: NotRequired[dict[str, DropMediaArtifactDict]]
    images: NotRequired[dict[str, DropMediaArtifactDict]]
    ads: NotRequired[dict[str, DropMediaArtifactDict]]
    research: NotRequired[dict[str, DropResearchArtifactDict]]
    concepts: NotRequired[dict[str, DropConceptArtifactDict]]
    storyboards: NotRequired[dict[str, DropStoryboardArtifactDict]]
    boards: NotRequired[dict[str, DropBoardArtifactDict]]
    quotes: NotRequired[dict[str, DropQuoteDict]]
    questions: NotRequired[dict[str, DropQuestionsArtifactDict]]
