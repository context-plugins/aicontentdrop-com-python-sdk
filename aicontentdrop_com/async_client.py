from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import AsyncAccount
from .apis.authentication import AsyncAuthentication
from .apis.batch import AsyncBatch
from .apis.discovery import AsyncDiscovery
from .apis.drops import AsyncDrops
from .apis.generation import AsyncGeneration
from .apis.models_api import AsyncModelsApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAicontentdropComClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAicontentdropComClient(BaseAicontentdropComClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        api_key_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AicontentdropComClient/2.7.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "2.7.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if api_key_auth is None:
            api_key_auth = os.environ.get("AICONTENTDROP_COM_API_KEY_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            api_key_auth=(
                AsyncBearerAuthScheme(api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
        )

    @cached_property
    def account(self) -> AsyncAccount:
        return AsyncAccount(self._raw_client, self._server, self._auth)

    @cached_property
    def authentication(self) -> AsyncAuthentication:
        return AsyncAuthentication(self._raw_client, self._server)

    @cached_property
    def batch(self) -> AsyncBatch:
        return AsyncBatch(self._raw_client, self._server)

    @cached_property
    def discovery(self) -> AsyncDiscovery:
        return AsyncDiscovery(self._raw_client, self._server)

    @cached_property
    def drops(self) -> AsyncDrops:
        return AsyncDrops(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> AsyncModelsApi:
        return AsyncModelsApi(self._raw_client, self._server)

    @cached_property
    def generation(self) -> AsyncGeneration:
        return AsyncGeneration(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAicontentdropComClient
