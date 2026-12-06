from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.claim_agent_token_error import ClaimAgentTokenErrorBody, claim_agent_token_error_mapper
from ..errors.get_account_error import GetAccountErrorBody, get_account_error_mapper
from ..errors.register_agent_error import RegisterAgentErrorBody, register_agent_error_mapper
from ..errors.revoke_agent_token_error import RevokeAgentTokenErrorBody, revoke_agent_token_error_mapper
from ..models.agent_auth_claim_request import AgentAuthClaimRequest, AgentAuthClaimRequestDict
from ..models.agent_auth_register_request import AgentAuthRegisterRequest, AgentAuthRegisterRequestDict
from ..models.agent_auth_revoke_request import AgentAuthRevokeRequest, AgentAuthRevokeRequestDict
from ..models.agent_auth_revoke_response import AgentAuthRevokeResponse
from ..models.agent_registration import AgentRegistration
from ..models.agent_token_claim import AgentTokenClaim
from ..models.v1_me_response import V1MeResponse
from ..server.server import Server


class Account:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountWithRawResponse(client, server, auth)

    def claim_agent_token(
        self,
        body: AgentAuthClaimRequest | AgentAuthClaimRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentTokenClaim:
        """Trade the client_id and client_secret from registration for a new 24-hour read-scoped bearer token. Use this
        when a token expires rather than registering again.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A refreshed read-scope bearer token for an existing client.

        Raises:
            ApiError: Unknown client_id or wrong client_secret Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.claim_agent_token(body, request_options=request_options))

    def get_account(self, *, request_options: RequestOptionsOrDict | None = None) -> V1MeResponse:
        """Identity, plan, and remaining credits for the account that owns the API key, plus the key's own name, scopes,
        and optional daily credit ceiling. The first call every integration should make — it verifies the key and tells
        you how much budget is available.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account details

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key Rate limited. Read Retry-After (header)
                or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_account(request_options=request_options))

    def register_agent(
        self,
        *,
        body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentRegistration:
        """Self-registration for unattended agents (WorkOS auth.md ``agent_auth``, identity type ``anonymous``). Returns
        a client_id/client_secret and an immediately usable read-scoped bearer token. The token only raises rate limits
        on the public read surface — it cannot generate, spend credits, or read an account. Generation needs an
        ``acd_live_`` key created by a signed-in human.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Registered. The response already contains a usable read-scope bearer token.

        Raises:
            ApiError: Unsupported identity_type Rate limited. Read Retry-After (header) or error.retry_after_seconds
                (body) — they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.register_agent(body=body, request_options=request_options))

    def revoke_agent_token(
        self,
        body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgentAuthRevokeResponse:
        """Invalidate a read-scoped agent token immediately. Per RFC 7009, revoking an already-invalid token is a
        success, not an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Revoked

        Raises:
            ApiError: No token supplied Rate limited. Read Retry-After (header) or error.retry_after_seconds (body).
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.revoke_agent_token(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountWithRawResponse:
        return self._with_raw_response


class AsyncAccount:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountWithRawResponse(client, server, auth)

    async def claim_agent_token(
        self,
        body: AgentAuthClaimRequest | AgentAuthClaimRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentTokenClaim:
        """Trade the client_id and client_secret from registration for a new 24-hour read-scoped bearer token. Use this
        when a token expires rather than registering again.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A refreshed read-scope bearer token for an existing client.

        Raises:
            ApiError: Unknown client_id or wrong client_secret Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.claim_agent_token(body, request_options=request_options))

    async def get_account(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> V1MeResponse:
        """Identity, plan, and remaining credits for the account that owns the API key, plus the key's own name, scopes,
        and optional daily credit ceiling. The first call every integration should make — it verifies the key and tells
        you how much budget is available.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Account details

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key Rate limited. Read Retry-After (header)
                or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_account(request_options=request_options))

    async def register_agent(
        self,
        *,
        body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentRegistration:
        """Self-registration for unattended agents (WorkOS auth.md ``agent_auth``, identity type ``anonymous``). Returns
        a client_id/client_secret and an immediately usable read-scoped bearer token. The token only raises rate limits
        on the public read surface — it cannot generate, spend credits, or read an account. Generation needs an
        ``acd_live_`` key created by a signed-in human.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Registered. The response already contains a usable read-scope bearer token.

        Raises:
            ApiError: Unsupported identity_type Rate limited. Read Retry-After (header) or error.retry_after_seconds
                (body) — they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.register_agent(body=body, request_options=request_options))

    async def revoke_agent_token(
        self,
        body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgentAuthRevokeResponse:
        """Invalidate a read-scoped agent token immediately. Per RFC 7009, revoking an already-invalid token is a
        success, not an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Revoked

        Raises:
            ApiError: No token supplied Rate limited. Read Retry-After (header) or error.retry_after_seconds (body).
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.revoke_agent_token(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccountWithRawResponse:
        return self._with_raw_response


class AccountWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def claim_agent_token(
        self,
        body: AgentAuthClaimRequest | AgentAuthClaimRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentTokenClaim, ClaimAgentTokenErrorBody]:
        """Trade the client_id and client_secret from registration for a new 24-hour read-scoped bearer token. Use this
        when a token expires rather than registering again.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/claim"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthClaimRequest | AgentAuthClaimRequestDict](body),
            decoder=json_decoder[AgentTokenClaim],
            error_mapper=claim_agent_token_error_mapper,
            request_options=request_options,
        )

    def get_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1MeResponse, GetAccountErrorBody]:
        """Identity, plan, and remaining credits for the account that owns the API key, plus the key's own name, scopes,
        and optional daily credit ceiling. The first call every integration should make — it verifies the key and tells
        you how much budget is available.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/me"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1MeResponse],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    def register_agent(
        self,
        *,
        body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentRegistration, RegisterAgentErrorBody]:
        """Self-registration for unattended agents (WorkOS auth.md ``agent_auth``, identity type ``anonymous``). Returns
        a client_id/client_secret and an immediately usable read-scoped bearer token. The token only raises rate limits
        on the public read surface — it cannot generate, spend credits, or read an account. Generation needs an
        ``acd_live_`` key created by a signed-in human.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None](body),
            decoder=json_decoder[AgentRegistration],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )

    def revoke_agent_token(
        self,
        body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentAuthRevokeResponse, RevokeAgentTokenErrorBody]:
        """Invalidate a read-scoped agent token immediately. Per RFC 7009, revoking an already-invalid token is a
        success, not an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/revoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthRevokeRequest | AgentAuthRevokeRequestDict](body),
            decoder=json_decoder[AgentAuthRevokeResponse],
            error_mapper=revoke_agent_token_error_mapper,
            request_options=request_options,
        )


class AsyncAccountWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def claim_agent_token(
        self,
        body: AgentAuthClaimRequest | AgentAuthClaimRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentTokenClaim, ClaimAgentTokenErrorBody]:
        """Trade the client_id and client_secret from registration for a new 24-hour read-scoped bearer token. Use this
        when a token expires rather than registering again.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/claim"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthClaimRequest | AgentAuthClaimRequestDict](body),
            decoder=async_json_decoder[AgentTokenClaim],
            error_mapper=claim_agent_token_error_mapper,
            request_options=request_options,
        )

    async def get_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1MeResponse, GetAccountErrorBody]:
        """Identity, plan, and remaining credits for the account that owns the API key, plus the key's own name, scopes,
        and optional daily credit ceiling. The first call every integration should make — it verifies the key and tells
        you how much budget is available.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/me"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1MeResponse],
            error_mapper=get_account_error_mapper,
            request_options=request_options,
        )

    async def register_agent(
        self,
        *,
        body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentRegistration, RegisterAgentErrorBody]:
        """Self-registration for unattended agents (WorkOS auth.md ``agent_auth``, identity type ``anonymous``). Returns
        a client_id/client_secret and an immediately usable read-scoped bearer token. The token only raises rate limits
        on the public read surface — it cannot generate, spend credits, or read an account. Generation needs an
        ``acd_live_`` key created by a signed-in human.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None](body),
            decoder=async_json_decoder[AgentRegistration],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )

    async def revoke_agent_token(
        self,
        body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgentAuthRevokeResponse, RevokeAgentTokenErrorBody]:
        """Invalidate a read-scoped agent token immediately. Per RFC 7009, revoking an already-invalid token is a
        success, not an error.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/agent/auth/revoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgentAuthRevokeRequest | AgentAuthRevokeRequestDict](body),
            decoder=async_json_decoder[AgentAuthRevokeResponse],
            error_mapper=revoke_agent_token_error_mapper,
            request_options=request_options,
        )
