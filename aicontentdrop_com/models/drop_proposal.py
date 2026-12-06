from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .proposal import Proposal, ProposalDict


class DropProposal(SdkBaseModel):
    """Fields read from a pasted page, for a person to edit and then start a drop from. ``brief`` carries only the
    fields that cleared their threshold; ``confidence`` carries a number for every field that was judged, including the
    ones that did not clear."""

    proposal: Proposal


class DropProposalDict(TypedDict):
    proposal: ProposalDict
