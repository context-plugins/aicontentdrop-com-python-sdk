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
from ..errors.run_batch_error import RunBatchErrorBody, run_batch_error_mapper
from ..models.v1_batch_request import V1BatchRequest, V1BatchRequestDict
from ..models.v1_batch_response import V1BatchResponse
from ..server.server import Server


class Batch:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = BatchWithRawResponse(client, server)

    def run_batch(
        self, body: V1BatchRequest | V1BatchRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1BatchResponse:
        """Dispatches up to 20 GET operations against the public read surface and returns their results in one envelope,
        so an agent acting on many items does not spend one request per item.

        **Reads only.** Generation is deliberately not batchable: a partial failure in a batch of money-spending calls
        leaves credits nobody can account for, so each generation keeps its own request and its own ``Idempotency-Key``.

        **Per-item status.** An operation that fails carries its own ``status`` and ``error``; the envelope is still
        200. No API key is required for the paths it accepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Every operation was dispatched. Inspect each result for its own status.

        Raises:
            ApiError: No operations, more than 20, or a malformed envelope. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body). Unexpected failure on our side. Retry once; nothing was charged.
                ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.run_batch(body, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchWithRawResponse:
        return self._with_raw_response


class AsyncBatch:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncBatchWithRawResponse(client, server)

    async def run_batch(
        self, body: V1BatchRequest | V1BatchRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1BatchResponse:
        """Dispatches up to 20 GET operations against the public read surface and returns their results in one envelope,
        so an agent acting on many items does not spend one request per item.

        **Reads only.** Generation is deliberately not batchable: a partial failure in a batch of money-spending calls
        leaves credits nobody can account for, so each generation keeps its own request and its own ``Idempotency-Key``.

        **Per-item status.** An operation that fails carries its own ``status`` and ``error``; the envelope is still
        200. No API key is required for the paths it accepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Every operation was dispatched. Inspect each result for its own status.

        Raises:
            ApiError: No operations, more than 20, or a malformed envelope. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body). Unexpected failure on our side. Retry once; nothing was charged.
                ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.run_batch(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBatchWithRawResponse:
        return self._with_raw_response


class BatchWithRawResponse(BaseRawResponse[RawClient, Server]):
    def run_batch(
        self, body: V1BatchRequest | V1BatchRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1BatchResponse, RunBatchErrorBody]:
        """Dispatches up to 20 GET operations against the public read surface and returns their results in one envelope,
        so an agent acting on many items does not spend one request per item.

        **Reads only.** Generation is deliberately not batchable: a partial failure in a batch of money-spending calls
        leaves credits nobody can account for, so each generation keeps its own request and its own ``Idempotency-Key``.

        **Per-item status.** An operation that fails carries its own ``status`` and ``error``; the envelope is still
        200. No API key is required for the paths it accepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/batch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1BatchRequest | V1BatchRequestDict](body),
            decoder=json_decoder[V1BatchResponse],
            error_mapper=run_batch_error_mapper,
            request_options=request_options,
        )


class AsyncBatchWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def run_batch(
        self, body: V1BatchRequest | V1BatchRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1BatchResponse, RunBatchErrorBody]:
        """Dispatches up to 20 GET operations against the public read surface and returns their results in one envelope,
        so an agent acting on many items does not spend one request per item.

        **Reads only.** Generation is deliberately not batchable: a partial failure in a batch of money-spending calls
        leaves credits nobody can account for, so each generation keeps its own request and its own ``Idempotency-Key``.

        **Per-item status.** An operation that fails carries its own ``status`` and ``error``; the envelope is still
        200. No API key is required for the paths it accepts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/batch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1BatchRequest | V1BatchRequestDict](body),
            decoder=async_json_decoder[V1BatchResponse],
            error_mapper=run_batch_error_mapper,
            request_options=request_options,
        )
