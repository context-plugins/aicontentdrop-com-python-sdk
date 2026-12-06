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
from ..errors.estimate_cost_batch_error import EstimateCostBatchErrorBody, estimate_cost_batch_error_mapper
from ..errors.estimate_model_cost_error import EstimateModelCostErrorBody, estimate_model_cost_error_mapper
from ..errors.list_models_error import ListModelsErrorBody, list_models_error_mapper
from ..errors.list_plans_error import ListPlansErrorBody, list_plans_error_mapper
from ..models.enums.type import Type, TypeOrStr
from ..models.plans import Plans
from ..models.v1_models_cost_request import V1ModelsCostRequest, V1ModelsCostRequestDict
from ..models.v1_models_cost_response import V1ModelsCostResponse
from ..models.v1_models_cost_response_estimate_cost_batch import V1ModelsCostResponseEstimateCostBatch
from ..models.v1_models_response import V1ModelsResponse
from ..server.server import Server


class ModelsApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ModelsApiWithRawResponse(client, server)

    def estimate_cost_batch(
        self,
        body: V1ModelsCostRequest | V1ModelsCostRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1ModelsCostResponseEstimateCostBatch:
        """Quote up to 50 model/quantity pairs in one request. Read-only — it never starts a generation. An agent
        planning a batch would otherwise loop the single-model endpoint and spend its rate-limit budget on arithmetic. A
        bad line returns a per-item error instead of failing the whole batch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-item quotes plus the batch total

        Raises:
            ApiError: Missing or oversized items array Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.estimate_cost_batch(body, request_options=request_options))

    def estimate_model_cost(
        self, id_: str, *, quantity: int | None = 1, request_options: RequestOptionsOrDict | None = None
    ) -> V1ModelsCostResponse:
        """Quote the credit cost of one or more generations with a model before committing. Dashed IDs are normalized to
        underscores. No API key required; sending one is accepted and simply identifies the caller.

        Args:
            id_: Model ID, e.g. kling_3_0
            quantity: Number of generations to quote
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cost estimate

        Raises:
            ApiError: No such resource (or not owned by this account) Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.estimate_model_cost(id_, quantity=quantity, request_options=request_options)
        )

    def list_models(
        self,
        *,
        type_: TypeOrStr | None = Type.VIDEO,
        max_credits: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1ModelsResponse:
        """Every generation model available on the platform with its flat per-generation credit cost. Model IDs use
        underscores (e.g. ``kling_3_0``, ``veo_3_fast``); dashed forms are accepted everywhere and normalized. No API
        key required; sending one is accepted and simply identifies the caller.

        Args:
            type_: Catalogue to list
            max_credits: Only models costing at most this many credits per generation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Model catalogue

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the same
                number — and wait that long. Retrying sooner extends the window rather than shortening it. Unexpected
                failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_models(type_=type_, max_credits=max_credits, request_options=request_options)
        )

    def list_plans(self, *, request_options: RequestOptionsOrDict | None = None) -> Plans:
        """Subscription plans with their monthly price and credit allocation, the one-time top-up packs, and the free
        tier, derived from the same constants checkout bills against. No API key required. Use this instead of scraping
        the pricing page, and /v1/models for what a credit buys on each model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Plans and prices

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the same
                number — and wait that long. Retrying sooner extends the window rather than shortening it. Unexpected
                failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_plans(request_options=request_options))

    @property
    def with_raw_response(self) -> ModelsApiWithRawResponse:
        return self._with_raw_response


class AsyncModelsApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncModelsApiWithRawResponse(client, server)

    async def estimate_cost_batch(
        self,
        body: V1ModelsCostRequest | V1ModelsCostRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1ModelsCostResponseEstimateCostBatch:
        """Quote up to 50 model/quantity pairs in one request. Read-only — it never starts a generation. An agent
        planning a batch would otherwise loop the single-model endpoint and spend its rate-limit budget on arithmetic. A
        bad line returns a per-item error instead of failing the whole batch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Per-item quotes plus the batch total

        Raises:
            ApiError: Missing or oversized items array Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.estimate_cost_batch(body, request_options=request_options))

    async def estimate_model_cost(
        self, id_: str, *, quantity: int | None = 1, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1ModelsCostResponse:
        """Quote the credit cost of one or more generations with a model before committing. Dashed IDs are normalized to
        underscores. No API key required; sending one is accepted and simply identifies the caller.

        Args:
            id_: Model ID, e.g. kling_3_0
            quantity: Number of generations to quote
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cost estimate

        Raises:
            ApiError: No such resource (or not owned by this account) Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.estimate_model_cost(id_, quantity=quantity, request_options=request_options)
        )

    async def list_models(
        self,
        *,
        type_: TypeOrStr | None = Type.VIDEO,
        max_credits: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1ModelsResponse:
        """Every generation model available on the platform with its flat per-generation credit cost. Model IDs use
        underscores (e.g. ``kling_3_0``, ``veo_3_fast``); dashed forms are accepted everywhere and normalized. No API
        key required; sending one is accepted and simply identifies the caller.

        Args:
            type_: Catalogue to list
            max_credits: Only models costing at most this many credits per generation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Model catalogue

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the same
                number — and wait that long. Retrying sooner extends the window rather than shortening it. Unexpected
                failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_models(
                type_=type_, max_credits=max_credits, request_options=request_options
            ),
        )

    async def list_plans(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Plans:
        """Subscription plans with their monthly price and credit allocation, the one-time top-up packs, and the free
        tier, derived from the same constants checkout bills against. No API key required. Use this instead of scraping
        the pricing page, and /v1/models for what a credit buys on each model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Plans and prices

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the same
                number — and wait that long. Retrying sooner extends the window rather than shortening it. Unexpected
                failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_plans(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncModelsApiWithRawResponse:
        return self._with_raw_response


class ModelsApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def estimate_cost_batch(
        self,
        body: V1ModelsCostRequest | V1ModelsCostRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1ModelsCostResponseEstimateCostBatch, EstimateCostBatchErrorBody]:
        """Quote up to 50 model/quantity pairs in one request. Read-only — it never starts a generation. An agent
        planning a batch would otherwise loop the single-model endpoint and spend its rate-limit budget on arithmetic. A
        bad line returns a per-item error instead of failing the whole batch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/models/cost"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1ModelsCostRequest | V1ModelsCostRequestDict](body),
            decoder=json_decoder[V1ModelsCostResponseEstimateCostBatch],
            error_mapper=estimate_cost_batch_error_mapper,
            request_options=request_options,
        )

    def estimate_model_cost(
        self, id_: str, *, quantity: int | None = 1, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1ModelsCostResponse, EstimateModelCostErrorBody]:
        """Quote the credit cost of one or more generations with a model before committing. Dashed IDs are normalized to
        underscores. No API key required; sending one is accepted and simply identifies the caller.

        Args:
            id_: Model ID, e.g. kling_3_0
            quantity: Number of generations to quote
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/models/{id}/cost"),
            path_params=[param[str]("id", id_)],
            query_params=[param[int | None]("quantity", quantity)],
            decoder=json_decoder[V1ModelsCostResponse],
            error_mapper=estimate_model_cost_error_mapper,
            request_options=request_options,
        )

    def list_models(
        self,
        *,
        type_: TypeOrStr | None = Type.VIDEO,
        max_credits: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1ModelsResponse, ListModelsErrorBody]:
        """Every generation model available on the platform with its flat per-generation credit cost. Model IDs use
        underscores (e.g. ``kling_3_0``, ``veo_3_fast``); dashed forms are accepted everywhere and normalized. No API
        key required; sending one is accepted and simply identifies the caller.

        Args:
            type_: Catalogue to list
            max_credits: Only models costing at most this many credits per generation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/models"),
            query_params=[param[TypeOrStr | None]("type", type_), param[float | None]("max_credits", max_credits)],
            decoder=json_decoder[V1ModelsResponse],
            error_mapper=list_models_error_mapper,
            request_options=request_options,
        )

    def list_plans(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Plans, ListPlansErrorBody]:
        """Subscription plans with their monthly price and credit allocation, the one-time top-up packs, and the free
        tier, derived from the same constants checkout bills against. No API key required. Use this instead of scraping
        the pricing page, and /v1/models for what a credit buys on each model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/plans"),
            decoder=json_decoder[Plans],
            error_mapper=list_plans_error_mapper,
            request_options=request_options,
        )


class AsyncModelsApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def estimate_cost_batch(
        self,
        body: V1ModelsCostRequest | V1ModelsCostRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1ModelsCostResponseEstimateCostBatch, EstimateCostBatchErrorBody]:
        """Quote up to 50 model/quantity pairs in one request. Read-only — it never starts a generation. An agent
        planning a batch would otherwise loop the single-model endpoint and spend its rate-limit budget on arithmetic. A
        bad line returns a per-item error instead of failing the whole batch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/models/cost"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1ModelsCostRequest | V1ModelsCostRequestDict](body),
            decoder=async_json_decoder[V1ModelsCostResponseEstimateCostBatch],
            error_mapper=estimate_cost_batch_error_mapper,
            request_options=request_options,
        )

    async def estimate_model_cost(
        self, id_: str, *, quantity: int | None = 1, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1ModelsCostResponse, EstimateModelCostErrorBody]:
        """Quote the credit cost of one or more generations with a model before committing. Dashed IDs are normalized to
        underscores. No API key required; sending one is accepted and simply identifies the caller.

        Args:
            id_: Model ID, e.g. kling_3_0
            quantity: Number of generations to quote
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/models/{id}/cost"),
            path_params=[param[str]("id", id_)],
            query_params=[param[int | None]("quantity", quantity)],
            decoder=async_json_decoder[V1ModelsCostResponse],
            error_mapper=estimate_model_cost_error_mapper,
            request_options=request_options,
        )

    async def list_models(
        self,
        *,
        type_: TypeOrStr | None = Type.VIDEO,
        max_credits: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1ModelsResponse, ListModelsErrorBody]:
        """Every generation model available on the platform with its flat per-generation credit cost. Model IDs use
        underscores (e.g. ``kling_3_0``, ``veo_3_fast``); dashed forms are accepted everywhere and normalized. No API
        key required; sending one is accepted and simply identifies the caller.

        Args:
            type_: Catalogue to list
            max_credits: Only models costing at most this many credits per generation
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/models"),
            query_params=[param[TypeOrStr | None]("type", type_), param[float | None]("max_credits", max_credits)],
            decoder=async_json_decoder[V1ModelsResponse],
            error_mapper=list_models_error_mapper,
            request_options=request_options,
        )

    async def list_plans(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Plans, ListPlansErrorBody]:
        """Subscription plans with their monthly price and credit allocation, the one-time top-up packs, and the free
        tier, derived from the same constants checkout bills against. No API key required. Use this instead of scraping
        the pricing page, and /v1/models for what a credit buys on each model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/plans"),
            decoder=async_json_decoder[Plans],
            error_mapper=list_plans_error_mapper,
            request_options=request_options,
        )
