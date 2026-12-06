from __future__ import annotations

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
from ..errors.generate_image_error import GenerateImageErrorBody, generate_image_error_mapper
from ..errors.generate_video_error import GenerateVideoErrorBody, generate_video_error_mapper
from ..errors.get_video_error import GetVideoErrorBody, get_video_error_mapper
from ..errors.list_videos_error import ListVideosErrorBody, list_videos_error_mapper
from ..models.enums.sandbox import SandboxOrStr
from ..models.enums.x_sandbox import XSandboxOrStr
from ..models.generation_accepted import GenerationAccepted
from ..models.v1_generate_image_request import V1GenerateImageRequest, V1GenerateImageRequestDict
from ..models.v1_generate_video_request import V1GenerateVideoRequest, V1GenerateVideoRequestDict
from ..models.v1_videos_response import V1VideosResponse
from ..models.video import Video
from ..server.server import Server


class Generation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GenerationWithRawResponse(client, server, auth)

    def generate_image(
        self,
        body: V1GenerateImageRequest | V1GenerateImageRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenerationAccepted:
        """Generates an image. Same authentication, billing, and error conventions as video generation. Model IDs come
        from GET /v1/models?type=image.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

        Raises:
            ApiError: Invalid request (missing prompt, bad imageUrl, unknown model, …) Missing, malformed, revoked, or
                budget-exhausted API key Insufficient credits The Idempotency-Key was already used with a different
                request body Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry
                the same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``GenerationError | Error
                | RawError``."""
        return unwrap(
            self._with_raw_response.generate_image(
                body,
                sandbox=sandbox,
                x_sandbox=x_sandbox,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def generate_video(
        self,
        body: V1GenerateVideoRequest | V1GenerateVideoRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenerationAccepted:
        """Submits a video generation and returns immediately with status ``generating``. Poll GET /v1/videos/{id}
        (every ~5 seconds) until status is ``completed`` (video_url populated) or ``failed``. Credits are deducted only
        on success. This endpoint shares its implementation with the website, so safety checks, model fallback, and
        credit accounting are identical; its error shape is ``{"error": ""}``.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

        Raises:
            ApiError: Invalid request (missing prompt, bad imageUrl, unknown model, …) Missing, malformed, revoked, or
                budget-exhausted API key Insufficient credits The Idempotency-Key was already used with a different
                request body Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry
                the same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``GenerationError | Error
                | RawError``."""
        return unwrap(
            self._with_raw_response.generate_video(
                body,
                sandbox=sandbox,
                x_sandbox=x_sandbox,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def get_video(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Video:
        """The polling half of submit-and-poll. status moves generating → completed (video_url populated) or → failed
        (error_message populated). Videos owned by other accounts read as 404.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Video record

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key No such resource (or not owned by this
                account) Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the
                same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_video(id_, request_options=request_options))

    def list_videos(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1VideosResponse:
        """Recent video generations for the account, newest first. Page by following ``next_cursor`` until it is null.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response``s ``next_cursor`. Preferred over offset: stable while the
                list grows.
            offset: Legacy offset paging. Kept for existing clients; prefer ``cursor``, which does not skip or duplicate
                rows when new generations arrive mid-scan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Video list

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key Rate limited. Read Retry-After (header)
                or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_videos(
                limit=limit, cursor=cursor, offset=offset, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GenerationWithRawResponse:
        return self._with_raw_response


class AsyncGeneration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGenerationWithRawResponse(client, server, auth)

    async def generate_image(
        self,
        body: V1GenerateImageRequest | V1GenerateImageRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenerationAccepted:
        """Generates an image. Same authentication, billing, and error conventions as video generation. Model IDs come
        from GET /v1/models?type=image.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

        Raises:
            ApiError: Invalid request (missing prompt, bad imageUrl, unknown model, …) Missing, malformed, revoked, or
                budget-exhausted API key Insufficient credits The Idempotency-Key was already used with a different
                request body Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry
                the same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``GenerationError | Error
                | RawError``."""
        return unwrap(
            await self._with_raw_response.generate_image(
                body,
                sandbox=sandbox,
                x_sandbox=x_sandbox,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def generate_video(
        self,
        body: V1GenerateVideoRequest | V1GenerateVideoRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenerationAccepted:
        """Submits a video generation and returns immediately with status ``generating``. Poll GET /v1/videos/{id}
        (every ~5 seconds) until status is ``completed`` (video_url populated) or ``failed``. Credits are deducted only
        on success. This endpoint shares its implementation with the website, so safety checks, model fallback, and
        credit accounting are identical; its error shape is ``{"error": ""}``.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

        Raises:
            ApiError: Invalid request (missing prompt, bad imageUrl, unknown model, …) Missing, malformed, revoked, or
                budget-exhausted API key Insufficient credits The Idempotency-Key was already used with a different
                request body Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry
                the same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``GenerationError | Error
                | RawError``."""
        return unwrap(
            await self._with_raw_response.generate_video(
                body,
                sandbox=sandbox,
                x_sandbox=x_sandbox,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def get_video(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Video:
        """The polling half of submit-and-poll. status moves generating → completed (video_url populated) or → failed
        (error_message populated). Videos owned by other accounts read as 404.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Video record

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key No such resource (or not owned by this
                account) Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) — they carry the
                same number — and wait that long. Retrying sooner extends the window rather than shortening it.
                Unexpected failure on our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_video(id_, request_options=request_options))

    async def list_videos(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1VideosResponse:
        """Recent video generations for the account, newest first. Page by following ``next_cursor`` until it is null.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response``s ``next_cursor`. Preferred over offset: stable while the
                list grows.
            offset: Legacy offset paging. Kept for existing clients; prefer ``cursor``, which does not skip or duplicate
                rows when new generations arrive mid-scan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Video list

        Raises:
            ApiError: Missing, malformed, revoked, or budget-exhausted API key Rate limited. Read Retry-After (header)
                or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_videos(
                limit=limit, cursor=cursor, offset=offset, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGenerationWithRawResponse:
        return self._with_raw_response


class GenerationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def generate_image(
        self,
        body: V1GenerateImageRequest | V1GenerateImageRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerationAccepted, GenerateImageErrorBody]:
        """Generates an image. Same authentication, billing, and error conventions as video generation. Model IDs come
        from GET /v1/models?type=image.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/generate/image"),
            query_params=[param[SandboxOrStr | None]("sandbox", sandbox)],
            headers=[
                param[XSandboxOrStr | None]("X-Sandbox", x_sandbox),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[V1GenerateImageRequest | V1GenerateImageRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[GenerationAccepted],
            error_mapper=generate_image_error_mapper,
            request_options=request_options,
        )

    def generate_video(
        self,
        body: V1GenerateVideoRequest | V1GenerateVideoRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerationAccepted, GenerateVideoErrorBody]:
        """Submits a video generation and returns immediately with status ``generating``. Poll GET /v1/videos/{id}
        (every ~5 seconds) until status is ``completed`` (video_url populated) or ``failed``. Credits are deducted only
        on success. This endpoint shares its implementation with the website, so safety checks, model fallback, and
        credit accounting are identical; its error shape is ``{"error": ""}``.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/generate/video"),
            query_params=[param[SandboxOrStr | None]("sandbox", sandbox)],
            headers=[
                param[XSandboxOrStr | None]("X-Sandbox", x_sandbox),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[V1GenerateVideoRequest | V1GenerateVideoRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[GenerationAccepted],
            error_mapper=generate_video_error_mapper,
            request_options=request_options,
        )

    def get_video(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Video, GetVideoErrorBody]:
        """The polling half of submit-and-poll. status moves generating → completed (video_url populated) or → failed
        (error_message populated). Videos owned by other accounts read as 404.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/videos/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[Video],
            error_mapper=get_video_error_mapper,
            request_options=request_options,
        )

    def list_videos(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1VideosResponse, ListVideosErrorBody]:
        """Recent video generations for the account, newest first. Page by following ``next_cursor`` until it is null.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response``s ``next_cursor`. Preferred over offset: stable while the
                list grows.
            offset: Legacy offset paging. Kept for existing clients; prefer ``cursor``, which does not skip or duplicate
                rows when new generations arrive mid-scan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/videos"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1VideosResponse],
            error_mapper=list_videos_error_mapper,
            request_options=request_options,
        )


class AsyncGenerationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def generate_image(
        self,
        body: V1GenerateImageRequest | V1GenerateImageRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerationAccepted, GenerateImageErrorBody]:
        """Generates an image. Same authentication, billing, and error conventions as video generation. Model IDs come
        from GET /v1/models?type=image.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/generate/image"),
            query_params=[param[SandboxOrStr | None]("sandbox", sandbox)],
            headers=[
                param[XSandboxOrStr | None]("X-Sandbox", x_sandbox),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[V1GenerateImageRequest | V1GenerateImageRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[GenerationAccepted],
            error_mapper=generate_image_error_mapper,
            request_options=request_options,
        )

    async def generate_video(
        self,
        body: V1GenerateVideoRequest | V1GenerateVideoRequestDict,
        *,
        sandbox: SandboxOrStr | None = None,
        x_sandbox: XSandboxOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerationAccepted, GenerateVideoErrorBody]:
        """Submits a video generation and returns immediately with status ``generating``. Poll GET /v1/videos/{id}
        (every ~5 seconds) until status is ``completed`` (video_url populated) or ``failed``. Credits are deducted only
        on success. This endpoint shares its implementation with the website, so safety checks, model fallback, and
        credit accounting are identical; its error shape is ``{"error": ""}``.

        **Async contract:** returns 202 with a ``Location`` header pointing at the poll URL; poll every ~5 seconds until
        ``status`` is ``completed`` or ``failed``. **Idempotency:** send ``Idempotency-Key`` so a retry cannot
        double-charge. **Sandbox:** send ``X-Sandbox: true`` to rehearse without spending credits.

        Args:
            body: The request body.
            sandbox: Query-parameter form of the X-Sandbox header, for clients that cannot set headers.
            x_sandbox: Send ``true`` to rehearse this call. Returns a synthetic completed generation: no provider call,
                no credits, no history row. Validation still runs. Works without an API key, so the response shape is
                observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.
            idempotency_key: Client-generated key (max 200 characters). A retry with the same key returns the FIRST
                response instead of starting a second generation. The same key with a different body is a 409. Keys are
                retained 24 hours.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/generate/video"),
            query_params=[param[SandboxOrStr | None]("sandbox", sandbox)],
            headers=[
                param[XSandboxOrStr | None]("X-Sandbox", x_sandbox),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[V1GenerateVideoRequest | V1GenerateVideoRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[GenerationAccepted],
            error_mapper=generate_video_error_mapper,
            request_options=request_options,
        )

    async def get_video(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Video, GetVideoErrorBody]:
        """The polling half of submit-and-poll. status moves generating → completed (video_url populated) or → failed
        (error_message populated). Videos owned by other accounts read as 404.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/videos/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[Video],
            error_mapper=get_video_error_mapper,
            request_options=request_options,
        )

    async def list_videos(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1VideosResponse, ListVideosErrorBody]:
        """Recent video generations for the account, newest first. Page by following ``next_cursor`` until it is null.

        Args:
            limit: Value sent with the request.
            cursor: Opaque cursor from a previous response``s ``next_cursor`. Preferred over offset: stable while the
                list grows.
            offset: Legacy offset paging. Kept for existing clients; prefer ``cursor``, which does not skip or duplicate
                rows when new generations arrive mid-scan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/videos"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1VideosResponse],
            error_mapper=list_videos_error_mapper,
            request_options=request_options,
        )
