from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """Stable machine-readable code. Branch on this, never on the message text."""

    INVALID_REQUEST = "invalid_request"
    INVALID_JSON = "invalid_json"
    PAYLOAD_TOO_LARGE = "payload_too_large"
    UNAUTHORIZED = "unauthorized"
    UNAUTHENTICATED = "unauthenticated"
    INVALID_CLIENT = "invalid_client"
    FORBIDDEN = "forbidden"
    NOT_FOUND = "not_found"
    UNKNOWN_ENDPOINT = "unknown_endpoint"
    UNKNOWN_MODEL = "unknown_model"
    METHOD_NOT_ALLOWED = "method_not_allowed"
    UNSUPPORTED_OPERATION = "unsupported_operation"
    UNSUPPORTED_IDENTITY_TYPE = "unsupported_identity_type"
    MISSING_QUERY = "missing_query"
    IDEMPOTENCY_CONFLICT = "idempotency_conflict"
    INSUFFICIENT_CREDITS = "insufficient_credits"
    SAFETY_REJECTED = "safety_rejected"
    RATE_LIMITED = "rate_limited"
    QUERY_TOO_LARGE = "query_too_large"
    OPERATION_FAILED = "operation_failed"
    PROVIDER_ERROR = "provider_error"
    INTERNAL_ERROR = "internal_error"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
