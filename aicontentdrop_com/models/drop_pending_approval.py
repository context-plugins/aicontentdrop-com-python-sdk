from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class DropPendingApproval(SdkBaseModel):
    """The decision a drop is waiting on. Pass ``task_id`` and ``quote_id`` back exactly as given to POST
    /v1/engine/runs/{id}/approve. The quote fixes the credit ceiling for that one step and lapses at ``expires_at``;
    once it lapses the engine prices the step again by itself, and ``quote_id`` is null until the new price lands."""

    task_id: UUID
    quote_id: str | None
    """The signed quote for that exact step. Null while a price that ran out is being refreshed: read the drop again in
    about a minute for the new one."""

    credits: float | None
    """The credit ceiling this decision fixes; null while the price is being refreshed."""

    what: str
    """What the step makes, in plain words."""

    expires_at: RFC3339DateTime | None
    """When this price lapses."""


class DropPendingApprovalDict(TypedDict):
    task_id: UUID
    quote_id: str | None
    credits: float | None
    what: str
    expires_at: RFC3339DateTime | None
