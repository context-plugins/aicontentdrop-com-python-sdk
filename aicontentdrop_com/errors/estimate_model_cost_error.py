from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

EstimateModelCostErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _EstimateModelCostError:
    def map(self, status_code: int, content: bytes) -> EstimateModelCostErrorBody:
        match status_code:
            case 404 | 429 | 500:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


estimate_model_cost_error_mapper: Final[ErrorMapper[EstimateModelCostErrorBody]] = _EstimateModelCostError()
