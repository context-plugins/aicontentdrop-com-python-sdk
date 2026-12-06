from __future__ import annotations

from typing import Literal

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .free_credits import FreeCredits, FreeCreditsDict
from .next_step import NextStep, NextStepDict


class SignupInitiated(SdkBaseModel):
    """202 from POST /v1/auth/register. The account is NOT usable yet — a human must click the emailed link. Relay
    ``message_for_human`` to your user rather than reporting success."""

    status: Literal["human_action_required"] = "human_action_required"
    email: EmailStr
    message_for_human: str
    """Written to be repeated verbatim to the person you are acting for."""

    next_step: NextStep
    free_credits: FreeCredits
    available_without_an_account: Optional[dict[str, str]] = UNSET
    """Surfaces usable immediately, so a blocked journey continues instead of stopping."""

    after_verification: Optional[dict[str, str]] = UNSET
    documentation: Optional[str] = UNSET


class SignupInitiatedDict(TypedDict):
    status: Literal["human_action_required"]
    email: EmailStr
    message_for_human: str
    next_step: NextStepDict
    free_credits: FreeCreditsDict
    available_without_an_account: NotRequired[dict[str, str]]
    after_verification: NotRequired[dict[str, str]]
    documentation: NotRequired[str]
