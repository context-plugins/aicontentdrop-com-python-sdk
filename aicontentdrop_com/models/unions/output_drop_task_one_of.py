from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..output import Output, OutputDict
from ..output_drop_task import OutputDropTask, OutputDropTaskDict

OutputDropTaskOneOf: TypeAlias = Annotated[Output | OutputDropTask | Unknown, Field(union_mode="left_to_right")]
"""Only on an episode step (``produce.drama``) or a recreation step (``analyze.reference``, ``plan.shotlist``,
``produce.recreate``): which project or recreation it works on, and whether the step adopted one it found. No other step
carries an output."""

OutputDropTaskOneOfDict: TypeAlias = OutputDict | OutputDropTaskDict
