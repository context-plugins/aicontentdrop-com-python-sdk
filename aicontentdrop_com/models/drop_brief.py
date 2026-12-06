from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.duration_s import DurationSOrInt
from .enums.goal import GoalOrStr
from .enums.lane import LaneOrStr
from .enums.reference_class import ReferenceClassOrStr
from .enums.type import TypeOrStr
from .reference import Reference, ReferenceDict
from .reference_facts import ReferenceFacts, ReferenceFactsDict


class DropBrief(SdkBaseModel):
    """What is being made, for what, how long, on which recipe. Every field is optional: a brief is filled in as it is
    settled. ``reference_class`` and ``reference_facts`` are settings, not questions: send the ``facts`` POST
    /v1/engine/analyze answered to skip the drop's own reading step, which otherwise copies that reading, or waits for
    it while a long clip is still being read; send a class to choose it yourself."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    goal: Optional[GoalOrStr] = UNSET
    duration_s: Optional[DurationSOrInt] = UNSET
    """Running time in seconds. A still image has none."""

    lane: Optional[LaneOrStr] = UNSET
    """Which recipe to follow. GET /v1/engine/lanes says which ones are open for this account; a closed one is refused
    with its reason."""

    reference: Optional[Reference] = UNSET
    """Where the material comes from. ``upload`` carries its url (for a reference read by POST /v1/engine/analyze, the
    ``reference_url`` it answered) and ``template`` its template id; a reference missing either is not one."""

    model: Optional[dict[str, Any]] = UNSET
    """A pinned model. Absent means the recipe's own default, revealed before anything is charged."""

    reference_class: Optional[ReferenceClassOrStr] = UNSET
    """What kind of material a reference is, as the reading judged it or as the caller set it: ``cel_anime`` (cel
    anime), ``western_animation`` (Western animation), ``3d_animation`` (3D animation), ``live_action`` (live action),
    ``ugc`` (a creator video), ``product`` (a product shot), ``unknown`` (not sure yet). It steers how a drop directs
    and reviews the work."""

    reference_facts: Optional[ReferenceFacts] = UNSET
    """What was seen in a reference, in words only: no frame, thumbnail or link to the media ever appears here. An
    answer always carries every list, empty when nothing of that kind was seen."""


class DropBriefDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    goal: NotRequired[GoalOrStr]
    duration_s: NotRequired[DurationSOrInt]
    lane: NotRequired[LaneOrStr]
    reference: NotRequired[ReferenceDict]
    model: NotRequired[dict[str, Any]]
    reference_class: NotRequired[ReferenceClassOrStr]
    reference_facts: NotRequired[ReferenceFactsDict]
