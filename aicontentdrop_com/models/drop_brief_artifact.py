from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .brand import Brand, BrandDict
from .drop_brief import DropBrief, DropBriefDict
from .drop_director_note import DropDirectorNote, DropDirectorNoteDict
from .enums.reference_class import ReferenceClassOrStr
from .enums.source import SourceOrStr
from .reference_facts import ReferenceFacts, ReferenceFactsDict


class DropBriefArtifact(SdkBaseModel):
    """The drop's settled brief, kept at ``run.entities.brief.current``, with what was read for it."""

    id: Literal["current"] = "current"
    brief: DropBrief
    """What is being made, for what, how long, on which recipe. Every field is optional: a brief is filled in as it is
    settled. ``reference_class`` and ``reference_facts`` are settings, not questions: send the ``facts`` POST
    /v1/engine/analyze answered to skip the drop's own reading step, which otherwise copies that reading, or waits for
    it while a long clip is still being read; send a class to choose it yourself."""

    source: SourceOrStr
    """Where the fields came from."""

    confidence: Optional[dict[str, float]] = UNSET
    """Field name to a number between 0 and 1, for the fields that were judged."""

    screenshot_url: Optional[str] = UNSET
    """The page the brief was read from, captured on this application's own storage."""

    brand: Optional[Brand] = UNSET
    """What a page read learned about the product."""

    read_at: Optional[RFC3339DateTime] = UNSET
    director_notes: Optional[list[DropDirectorNote]] = UNSET
    """The Director's notes: which directions this drop planned with, and why."""

    reference_class: Optional[ReferenceClassOrStr] = UNSET
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""

    reference_facts: Optional[ReferenceFacts] = UNSET
    """What was seen in a reference, in words only: no frame, thumbnail or link to the media ever appears here. An
    answer always carries every list, empty when nothing of that kind was seen."""

    reference_id: Optional[str] = UNSET
    """The reference this brief was made from: GET /v1/engine/references/{id} reads its words."""

    created_at: Optional[RFC3339DateTime] = UNSET


class DropBriefArtifactDict(TypedDict):
    id: Literal["current"]
    brief: DropBriefDict
    source: SourceOrStr
    confidence: NotRequired[dict[str, float]]
    screenshot_url: NotRequired[str]
    brand: NotRequired[BrandDict]
    read_at: NotRequired[RFC3339DateTime]
    director_notes: NotRequired[list[DropDirectorNoteDict]]
    reference_class: NotRequired[ReferenceClassOrStr]
    reference_facts: NotRequired[ReferenceFactsDict]
    reference_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
