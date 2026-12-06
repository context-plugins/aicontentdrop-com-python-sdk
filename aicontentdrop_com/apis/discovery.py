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
from ..errors.ask_natural_language_error import AskNaturalLanguageErrorBody, ask_natural_language_error_mapper
from ..errors.ask_natural_language_get_error import (
    AskNaturalLanguageGetErrorBody,
    ask_natural_language_get_error_mapper,
)
from ..errors.get_agent_skills_index_error import GetAgentSkillsIndexErrorBody, get_agent_skills_index_error_mapper
from ..errors.get_api_index_error import GetApiIndexErrorBody, get_api_index_error_mapper
from ..models.agent_skills_index import AgentSkillsIndex
from ..models.ask_request import AskRequest, AskRequestDict
from ..models.ask_response import AskResponse
from ..models.v1_response import V1Response
from ..server.server import Server


class Discovery:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DiscoveryWithRawResponse(client, server)

    def ask_natural_language(
        self, body: AskRequest | AskRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> AskResponse:
        """Ask a natural-language question about the model catalogue or our published guides and get Schema.org-shaped
        JSON results. Implements the NLWeb /ask convention (github.com/microsoft/NLWeb). Read-only, no API key,
        keyword-routed (no LLM call), 60 requests/minute. Use it for discovery; use POST /v1/generate/video to actually
        generate. Set ``prefer.streaming: true`` (or send ``Accept: text/event-stream``) for an SSE response with
        ``start``, ``result``, and ``complete`` events.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked results

        Raises:
            ApiError: The query was missing or unusable. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.ask_natural_language(body, request_options=request_options))

    def ask_natural_language_get(
        self, query: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AskResponse:
        """Identical to POST /ask, with the question supplied as the ``query`` query-string parameter. Provided because
        some agent HTTP clients cannot send a request body on a discovery call.

        Args:
            query: The question, in natural language
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked results

        Raises:
            ApiError: The query was missing or unusable. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.ask_natural_language_get(query, request_options=request_options))

    def get_agent_skills_index(self, *, request_options: RequestOptionsOrDict | None = None) -> AgentSkillsIndex:
        """Agent Skills Discovery index (v0.2.0 schema): downloadable SKILL.md guides with SHA-256 digests, covering AI
        video prompt craft, 30-second UGC ad scripting, and AI video model selection. Artifacts live under
        /agent-skills/{name}.md.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The published agent skills, each with a URL and a content digest.

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body). Unexpected failure on
                our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_agent_skills_index(request_options=request_options))

    def get_api_index(self, *, request_options: RequestOptionsOrDict | None = None) -> V1Response:
        """Unauthenticated index of the /v1 surface: endpoint list, authentication scheme, documentation URL, and the
        MCP endpoint. The starting point for an agent that only knows the domain.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API index

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body). Unexpected failure on
                our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_api_index(request_options=request_options))

    @property
    def with_raw_response(self) -> DiscoveryWithRawResponse:
        return self._with_raw_response


class AsyncDiscovery:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDiscoveryWithRawResponse(client, server)

    async def ask_natural_language(
        self, body: AskRequest | AskRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AskResponse:
        """Ask a natural-language question about the model catalogue or our published guides and get Schema.org-shaped
        JSON results. Implements the NLWeb /ask convention (github.com/microsoft/NLWeb). Read-only, no API key,
        keyword-routed (no LLM call), 60 requests/minute. Use it for discovery; use POST /v1/generate/video to actually
        generate. Set ``prefer.streaming: true`` (or send ``Accept: text/event-stream``) for an SSE response with
        ``start``, ``result``, and ``complete`` events.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked results

        Raises:
            ApiError: The query was missing or unusable. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.ask_natural_language(body, request_options=request_options))

    async def ask_natural_language_get(
        self, query: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AskResponse:
        """Identical to POST /ask, with the question supplied as the ``query`` query-string parameter. Provided because
        some agent HTTP clients cannot send a request body on a discovery call.

        Args:
            query: The question, in natural language
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked results

        Raises:
            ApiError: The query was missing or unusable. Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side. Retry once; nothing was
                charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.ask_natural_language_get(query, request_options=request_options))

    async def get_agent_skills_index(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AgentSkillsIndex:
        """Agent Skills Discovery index (v0.2.0 schema): downloadable SKILL.md guides with SHA-256 digests, covering AI
        video prompt craft, 30-second UGC ad scripting, and AI video model selection. Artifacts live under
        /agent-skills/{name}.md.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The published agent skills, each with a URL and a content digest.

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body). Unexpected failure on
                our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_agent_skills_index(request_options=request_options))

    async def get_api_index(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> V1Response:
        """Unauthenticated index of the /v1 surface: endpoint list, authentication scheme, documentation URL, and the
        MCP endpoint. The starting point for an agent that only knows the domain.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API index

        Raises:
            ApiError: Rate limited. Read Retry-After (header) or error.retry_after_seconds (body). Unexpected failure on
                our side. Retry once; nothing was charged. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_api_index(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDiscoveryWithRawResponse:
        return self._with_raw_response


class DiscoveryWithRawResponse(BaseRawResponse[RawClient, Server]):
    def ask_natural_language(
        self, body: AskRequest | AskRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AskResponse, AskNaturalLanguageErrorBody]:
        """Ask a natural-language question about the model catalogue or our published guides and get Schema.org-shaped
        JSON results. Implements the NLWeb /ask convention (github.com/microsoft/NLWeb). Read-only, no API key,
        keyword-routed (no LLM call), 60 requests/minute. Use it for discovery; use POST /v1/generate/video to actually
        generate. Set ``prefer.streaming: true`` (or send ``Accept: text/event-stream``) for an SSE response with
        ``start``, ``result``, and ``complete`` events.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ask"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AskRequest | AskRequestDict](body),
            decoder=json_decoder[AskResponse],
            error_mapper=ask_natural_language_error_mapper,
            request_options=request_options,
        )

    def ask_natural_language_get(
        self, query: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AskResponse, AskNaturalLanguageGetErrorBody]:
        """Identical to POST /ask, with the question supplied as the ``query`` query-string parameter. Provided because
        some agent HTTP clients cannot send a request body on a discovery call.

        Args:
            query: The question, in natural language
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ask"),
            query_params=[param[str]("query", query)],
            decoder=json_decoder[AskResponse],
            error_mapper=ask_natural_language_get_error_mapper,
            request_options=request_options,
        )

    def get_agent_skills_index(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AgentSkillsIndex, GetAgentSkillsIndexErrorBody]:
        """Agent Skills Discovery index (v0.2.0 schema): downloadable SKILL.md guides with SHA-256 digests, covering AI
        video prompt craft, 30-second UGC ad scripting, and AI video model selection. Artifacts live under
        /agent-skills/{name}.md.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/.well-known/agent-skills/index.json"),
            decoder=json_decoder[AgentSkillsIndex],
            error_mapper=get_agent_skills_index_error_mapper,
            request_options=request_options,
        )

    def get_api_index(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1Response, GetApiIndexErrorBody]:
        """Unauthenticated index of the /v1 surface: endpoint list, authentication scheme, documentation URL, and the
        MCP endpoint. The starting point for an agent that only knows the domain.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1"),
            decoder=json_decoder[V1Response],
            error_mapper=get_api_index_error_mapper,
            request_options=request_options,
        )


class AsyncDiscoveryWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def ask_natural_language(
        self, body: AskRequest | AskRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AskResponse, AskNaturalLanguageErrorBody]:
        """Ask a natural-language question about the model catalogue or our published guides and get Schema.org-shaped
        JSON results. Implements the NLWeb /ask convention (github.com/microsoft/NLWeb). Read-only, no API key,
        keyword-routed (no LLM call), 60 requests/minute. Use it for discovery; use POST /v1/generate/video to actually
        generate. Set ``prefer.streaming: true`` (or send ``Accept: text/event-stream``) for an SSE response with
        ``start``, ``result``, and ``complete`` events.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ask"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AskRequest | AskRequestDict](body),
            decoder=async_json_decoder[AskResponse],
            error_mapper=ask_natural_language_error_mapper,
            request_options=request_options,
        )

    async def ask_natural_language_get(
        self, query: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AskResponse, AskNaturalLanguageGetErrorBody]:
        """Identical to POST /ask, with the question supplied as the ``query`` query-string parameter. Provided because
        some agent HTTP clients cannot send a request body on a discovery call.

        Args:
            query: The question, in natural language
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ask"),
            query_params=[param[str]("query", query)],
            decoder=async_json_decoder[AskResponse],
            error_mapper=ask_natural_language_get_error_mapper,
            request_options=request_options,
        )

    async def get_agent_skills_index(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AgentSkillsIndex, GetAgentSkillsIndexErrorBody]:
        """Agent Skills Discovery index (v0.2.0 schema): downloadable SKILL.md guides with SHA-256 digests, covering AI
        video prompt craft, 30-second UGC ad scripting, and AI video model selection. Artifacts live under
        /agent-skills/{name}.md.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/.well-known/agent-skills/index.json"),
            decoder=async_json_decoder[AgentSkillsIndex],
            error_mapper=get_agent_skills_index_error_mapper,
            request_options=request_options,
        )

    async def get_api_index(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1Response, GetApiIndexErrorBody]:
        """Unauthenticated index of the /v1 surface: endpoint list, authentication scheme, documentation URL, and the
        MCP endpoint. The starting point for an agent that only knows the domain.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1"),
            decoder=async_json_decoder[V1Response],
            error_mapper=get_api_index_error_mapper,
            request_options=request_options,
        )
