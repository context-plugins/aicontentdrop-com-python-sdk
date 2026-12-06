from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorVisionUnavailable(str, Enum):
    VISION_UNAVAILABLE = "vision_unavailable"
    ANALYSIS_CAP = "analysis_cap"
    RIGHTS_REQUIRED = "rights_required"
    BAD_REQUEST = "bad_request"
    BAD_UPLOAD = "bad_upload"
    BAD_URL = "bad_url"
    FETCH_FAILED = "fetch_failed"
    REFERENCE_UNREADABLE = "reference_unreadable"
    TOO_LARGE = "too_large"
    UNSUPPORTED_TYPE = "unsupported_type"
    REFERENCE_STORAGE_UNAVAILABLE = "reference_storage_unavailable"
    REFERENCE_BUSY = "reference_busy"
    INSUFFICIENT_SCOPE = "insufficient_scope"
    UPLOAD_TIMEOUT = "upload_timeout"

    __str__ = str.__str__


ErrorVisionUnavailableOrStr: TypeAlias = Annotated[
    ErrorVisionUnavailable | str, open_enum_validator(ErrorVisionUnavailable)
]
