from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import Account
from .apis.authentication import Authentication
from .apis.batch import Batch
from .apis.discovery import Discovery
from .apis.drops import Drops
from .apis.generation import Generation
from .apis.models_api import ModelsApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAicontentdropComClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AicontentdropComClient(BaseAicontentdropComClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        api_key_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            api_key_auth=(
                BearerAuthScheme(api_key_auth) if api_key_auth is not None else UnconfiguredAuthScheme("api_key_auth")
            ),
        )

    @cached_property
    def account(self) -> Account:
        return Account(self._raw_client, self._server, self._auth)

    @cached_property
    def authentication(self) -> Authentication:
        return Authentication(self._raw_client, self._server)

    @cached_property
    def batch(self) -> Batch:
        return Batch(self._raw_client, self._server)

    @cached_property
    def discovery(self) -> Discovery:
        return Discovery(self._raw_client, self._server)

    @cached_property
    def drops(self) -> Drops:
        return Drops(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> ModelsApi:
        return ModelsApi(self._raw_client, self._server)

    @cached_property
    def generation(self) -> Generation:
        return Generation(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AicontentdropComClient
