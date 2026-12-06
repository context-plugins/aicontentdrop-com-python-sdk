from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.initiate_signup_error import InitiateSignupErrorBody, initiate_signup_error_mapper
from ..models.signup_initiated import SignupInitiated
from ..models.v1_auth_register_request import V1AuthRegisterRequest, V1AuthRegisterRequestDict
from ..server.server import Server


class Authentication:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AuthenticationWithRawResponse(client, server)

    def initiate_signup(
        self,
        body: V1AuthRegisterRequest | V1AuthRegisterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SignupInitiated:
        """Sends the given address a sign-in link and returns 202. The account is not usable until the human clicks it —
        that click is what confirms the mailbox and releases the 10 free credits, and it is the one step an agent cannot
        perform. There is deliberately NO password parameter: an agent should never hold a user's password. An address
        that already has an account gets the same response, so this cannot be used to test who is registered. Rate
        limited to 5 per hour per IP.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sign-in link sent. Tell the human to click it.

        Raises:
            ApiError: The request was malformed. ``error.code`` names the class of problem and ``error.message`` names
                the field. Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the
                same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. The sign-in email could not be sent.
                The human can sign up at /register. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.initiate_signup(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AuthenticationWithRawResponse:
        return self._with_raw_response


class AsyncAuthentication:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAuthenticationWithRawResponse(client, server)

    async def initiate_signup(
        self,
        body: V1AuthRegisterRequest | V1AuthRegisterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SignupInitiated:
        """Sends the given address a sign-in link and returns 202. The account is not usable until the human clicks it —
        that click is what confirms the mailbox and releases the 10 free credits, and it is the one step an agent cannot
        perform. There is deliberately NO password parameter: an agent should never hold a user's password. An address
        that already has an account gets the same response, so this cannot be used to test who is registered. Rate
        limited to 5 per hour per IP.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sign-in link sent. Tell the human to click it.

        Raises:
            ApiError: The request was malformed. ``error.code`` names the class of problem and ``error.message`` names
                the field. Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the
                same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. The sign-in email could not be sent.
                The human can sign up at /register. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.initiate_signup(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAuthenticationWithRawResponse:
        return self._with_raw_response


class AuthenticationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def initiate_signup(
        self,
        body: V1AuthRegisterRequest | V1AuthRegisterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SignupInitiated, InitiateSignupErrorBody]:
        """Sends the given address a sign-in link and returns 202. The account is not usable until the human clicks it —
        that click is what confirms the mailbox and releases the 10 free credits, and it is the one step an agent cannot
        perform. There is deliberately NO password parameter: an agent should never hold a user's password. An address
        that already has an account gets the same response, so this cannot be used to test who is registered. Rate
        limited to 5 per hour per IP.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AuthRegisterRequest | V1AuthRegisterRequestDict](body),
            decoder=json_decoder[SignupInitiated],
            error_mapper=initiate_signup_error_mapper,
            request_options=request_options,
        )


class AsyncAuthenticationWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def initiate_signup(
        self,
        body: V1AuthRegisterRequest | V1AuthRegisterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SignupInitiated, InitiateSignupErrorBody]:
        """Sends the given address a sign-in link and returns 202. The account is not usable until the human clicks it —
        that click is what confirms the mailbox and releases the 10 free credits, and it is the one step an agent cannot
        perform. There is deliberately NO password parameter: an agent should never hold a user's password. An address
        that already has an account gets the same response, so this cannot be used to test who is registered. Rate
        limited to 5 per hour per IP.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1AuthRegisterRequest | V1AuthRegisterRequestDict](body),
            decoder=async_json_decoder[SignupInitiated],
            error_mapper=initiate_signup_error_mapper,
            request_options=request_options,
        )
