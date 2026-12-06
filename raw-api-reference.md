# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AicontentdropComClient](aicontentdrop_com/client.py)

## Account

> Source: [Account](aicontentdrop_com/apis/account.py)

<details>
<summary><code>def claim_agent_token(body: AgentAuthClaimRequest | AgentAuthClaimRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentTokenClaim, ClaimAgentTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Trade the client_id and client_secret from registration for a new 24-hour read-scoped bearer token. Use this when a token expires rather than registering again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.claim_agent_token(
    AgentAuthClaimRequest(client_id="some example string", client_secret="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentTokenClaim
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimAgentTokenErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.claim_agent_token(
    AgentAuthClaimRequest(client_id="some example string", client_secret="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentTokenClaim
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClaimAgentTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentAuthClaimRequest](aicontentdrop_com/models/agent_auth_claim_request.py) \| [AgentAuthClaimRequestDict](aicontentdrop_com/models/agent_auth_claim_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AgentTokenClaim](aicontentdrop_com/models/agent_token_claim.py), [ClaimAgentTokenErrorBody](aicontentdrop_com/errors/claim_agent_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentTokenClaim](aicontentdrop_com/models/agent_token_claim.py)</code> -- A refreshed read-scope bearer token for an existing client.

**On `Failure`**: `error` is <code>[ClaimAgentTokenErrorBody](aicontentdrop_com/errors/claim_agent_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1MeResponse, GetAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Identity, plan, and remaining credits for the account that owns the API key, plus the key's own name, scopes, and optional daily credit ceiling. The first call every integration should make — it verifies the key and tells you how much budget is available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1MeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.get_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1MeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1MeResponse](aicontentdrop_com/models/v1_me_response.py), [GetAccountErrorBody](aicontentdrop_com/errors/get_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1MeResponse](aicontentdrop_com/models/v1_me_response.py)</code> -- Account details

**On `Failure`**: `error` is <code>[GetAccountErrorBody](aicontentdrop_com/errors/get_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_agent(*, body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentRegistration, RegisterAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Self-registration for unattended agents (WorkOS auth.md `agent_auth`, identity type `anonymous`). Returns a client_id/client_secret and an immediately usable read-scoped bearer token. The token only raises rate limits on the public read surface — it cannot generate, spend credits, or read an account. Generation needs an `acd_live_` key created by a signed-in human.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.register_agent()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentRegistration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterAgentErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.register_agent()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentRegistration
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentAuthRegisterRequest](aicontentdrop_com/models/agent_auth_register_request.py) \| [AgentAuthRegisterRequestDict](aicontentdrop_com/models/agent_auth_register_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AgentRegistration](aicontentdrop_com/models/agent_registration.py), [RegisterAgentErrorBody](aicontentdrop_com/errors/register_agent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentRegistration](aicontentdrop_com/models/agent_registration.py)</code> -- Registered. The response already contains a usable read-scope bearer token.

**On `Failure`**: `error` is <code>[RegisterAgentErrorBody](aicontentdrop_com/errors/register_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_agent_token(body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentAuthRevokeResponse, RevokeAgentTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invalidate a read-scoped agent token immediately. Per RFC 7009, revoking an already-invalid token is a success, not an error.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.revoke_agent_token(AgentAuthRevokeRequest(token="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentAuthRevokeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeAgentTokenErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.revoke_agent_token(
    AgentAuthRevokeRequest(token="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentAuthRevokeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeAgentTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AgentAuthRevokeRequest](aicontentdrop_com/models/agent_auth_revoke_request.py) \| [AgentAuthRevokeRequestDict](aicontentdrop_com/models/agent_auth_revoke_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AgentAuthRevokeResponse](aicontentdrop_com/models/agent_auth_revoke_response.py), [RevokeAgentTokenErrorBody](aicontentdrop_com/errors/revoke_agent_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentAuthRevokeResponse](aicontentdrop_com/models/agent_auth_revoke_response.py)</code> -- Revoked

**On `Failure`**: `error` is <code>[RevokeAgentTokenErrorBody](aicontentdrop_com/errors/revoke_agent_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Authentication

> Source: [Authentication](aicontentdrop_com/apis/authentication.py)

<details>
<summary><code>def initiate_signup(body: V1AuthRegisterRequest | V1AuthRegisterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SignupInitiated, InitiateSignupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends the given address a sign-in link and returns 202. The account is not usable until the human clicks it — that click is what confirms the mailbox and releases the 10 free credits, and it is the one step an agent cannot perform. There is deliberately NO password parameter: an agent should never hold a user's password. An address that already has an account gets the same response, so this cannot be used to test who is registered. Rate limited to 5 per hour per IP.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authentication.with_raw_response.initiate_signup(V1AuthRegisterRequest(email="person@example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SignupInitiated
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateSignupErrorBody
```

**Async**

```python
result = await async_client.authentication.with_raw_response.initiate_signup(
    V1AuthRegisterRequest(email="person@example.com")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SignupInitiated
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateSignupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1AuthRegisterRequest](aicontentdrop_com/models/v1_auth_register_request.py) \| [V1AuthRegisterRequestDict](aicontentdrop_com/models/v1_auth_register_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[SignupInitiated](aicontentdrop_com/models/signup_initiated.py), [InitiateSignupErrorBody](aicontentdrop_com/errors/initiate_signup_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SignupInitiated](aicontentdrop_com/models/signup_initiated.py)</code> -- Sign-in link sent. Tell the human to click it.

**On `Failure`**: `error` is <code>[InitiateSignupErrorBody](aicontentdrop_com/errors/initiate_signup_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500, 502 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Batch

> Source: [Batch](aicontentdrop_com/apis/batch.py)

<details>
<summary><code>def run_batch(body: V1BatchRequest | V1BatchRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1BatchResponse, RunBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dispatches up to 20 GET operations against the public read surface and returns their results in one envelope, so an agent acting on many items does not spend one request per item.

**Reads only.** Generation is deliberately not batchable: a partial failure in a batch of money-spending calls leaves credits nobody can account for, so each generation keeps its own request and its own `Idempotency-Key`.

**Per-item status.** An operation that fails carries its own `status` and `error`; the envelope is still 200. No API key is required for the paths it accepts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch.with_raw_response.run_batch(V1BatchRequest(operations=[Operation(path="some example string")]))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1BatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunBatchErrorBody
```

**Async**

```python
result = await async_client.batch.with_raw_response.run_batch(
    V1BatchRequest(operations=[Operation(path="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1BatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RunBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1BatchRequest](aicontentdrop_com/models/v1_batch_request.py) \| [V1BatchRequestDict](aicontentdrop_com/models/v1_batch_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1BatchResponse](aicontentdrop_com/models/v1_batch_response.py), [RunBatchErrorBody](aicontentdrop_com/errors/run_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1BatchResponse](aicontentdrop_com/models/v1_batch_response.py)</code> -- Every operation was dispatched. Inspect each result for its own status.

**On `Failure`**: `error` is <code>[RunBatchErrorBody](aicontentdrop_com/errors/run_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Discovery

> Source: [Discovery](aicontentdrop_com/apis/discovery.py)

<details>
<summary><code>def ask_natural_language(body: AskRequest | AskRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AskResponse, AskNaturalLanguageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ask a natural-language question about the model catalogue or our published guides and get Schema.org-shaped JSON results. Implements the NLWeb /ask convention (github.com/microsoft/NLWeb). Read-only, no API key, keyword-routed (no LLM call), 60 requests/minute. Use it for discovery; use POST /v1/generate/video to actually generate. Set `prefer.streaming: true` (or send `Accept: text/event-stream`) for an SSE response with `start`, `result`, and `complete` events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.ask_natural_language(AskRequest(query="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskNaturalLanguageErrorBody
```

**Async**

```python
result = await async_client.discovery.with_raw_response.ask_natural_language(AskRequest(query="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskNaturalLanguageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AskRequest](aicontentdrop_com/models/ask_request.py) \| [AskRequestDict](aicontentdrop_com/models/ask_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AskResponse](aicontentdrop_com/models/ask_response.py), [AskNaturalLanguageErrorBody](aicontentdrop_com/errors/ask_natural_language_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AskResponse](aicontentdrop_com/models/ask_response.py)</code> -- Ranked results

**On `Failure`**: `error` is <code>[AskNaturalLanguageErrorBody](aicontentdrop_com/errors/ask_natural_language_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def ask_natural_language_get(query: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AskResponse, AskNaturalLanguageGetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Identical to POST /ask, with the question supplied as the `query` query-string parameter. Provided because some agent HTTP clients cannot send a request body on a discovery call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.ask_natural_language_get("which video models cost under 15 credits?")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskNaturalLanguageGetErrorBody
```

**Async**

```python
result = await async_client.discovery.with_raw_response.ask_natural_language_get(
    "which video models cost under 15 credits?"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AskResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskNaturalLanguageGetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | The question, in natural language |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AskResponse](aicontentdrop_com/models/ask_response.py), [AskNaturalLanguageGetErrorBody](aicontentdrop_com/errors/ask_natural_language_get_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AskResponse](aicontentdrop_com/models/ask_response.py)</code> -- Ranked results

**On `Failure`**: `error` is <code>[AskNaturalLanguageGetErrorBody](aicontentdrop_com/errors/ask_natural_language_get_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_agent_skills_index(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AgentSkillsIndex, GetAgentSkillsIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Agent Skills Discovery index (v0.2.0 schema): downloadable SKILL.md guides with SHA-256 digests, covering AI video prompt craft, 30-second UGC ad scripting, and AI video model selection. Artifacts live under /agent-skills/{name}.md.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.get_agent_skills_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentSkillsIndex
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentSkillsIndexErrorBody
```

**Async**

```python
result = await async_client.discovery.with_raw_response.get_agent_skills_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AgentSkillsIndex
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAgentSkillsIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[AgentSkillsIndex](aicontentdrop_com/models/agent_skills_index.py), [GetAgentSkillsIndexErrorBody](aicontentdrop_com/errors/get_agent_skills_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AgentSkillsIndex](aicontentdrop_com/models/agent_skills_index.py)</code> -- The published agent skills, each with a URL and a content digest.

**On `Failure`**: `error` is <code>[GetAgentSkillsIndexErrorBody](aicontentdrop_com/errors/get_agent_skills_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_index(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1Response, GetApiIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unauthenticated index of the /v1 surface: endpoint list, authentication scheme, documentation URL, and the MCP endpoint. The starting point for an agent that only knows the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.discovery.with_raw_response.get_api_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiIndexErrorBody
```

**Async**

```python
result = await async_client.discovery.with_raw_response.get_api_index()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1Response](aicontentdrop_com/models/v1_response.py), [GetApiIndexErrorBody](aicontentdrop_com/errors/get_api_index_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1Response](aicontentdrop_com/models/v1_response.py)</code> -- API index

**On `Failure`**: `error` is <code>[GetApiIndexErrorBody](aicontentdrop_com/errors/get_api_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Drops

> Source: [Drops](aicontentdrop_com/apis/drops.py)

<details>
<summary><code>def act_on_drop_artifact(id_: UUID, action_id: str, body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropActionTaken, ActOnDropArtifactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Run one of the actions an artifact offers in its `actions` list on GET /v1/engine/runs/{id}: for example a `try-model-…` action, which makes a finished piece again on another model. Name the artifact; the action is worked out again from the drop as it is now, so one the drop no longer offers is refused with 409 `ACTION_UNAVAILABLE`. Nothing here charges by itself: a step that costs credits is priced first and waits for POST /v1/engine/runs/{id}/approve like every other step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.act_on_drop_artifact(
    UUID("00000000-0000-0000-0000-000000000000"),
    "some example string",
    V1EngineRunsActionsRequest(artifact_id="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropActionTaken
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActOnDropArtifactErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.act_on_drop_artifact(
    UUID("00000000-0000-0000-0000-000000000000"),
    "some example string",
    V1EngineRunsActionsRequest(artifact_id="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropActionTaken
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActOnDropArtifactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>action_id</code> | <code>str</code> | The `id` of one entry in the artifact's `actions` list. |
| <code>body</code> | <code>[V1EngineRunsActionsRequest](aicontentdrop_com/models/v1_engine_runs_actions_request.py) \| [V1EngineRunsActionsRequestDict](aicontentdrop_com/models/v1_engine_runs_actions_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropActionTaken](aicontentdrop_com/models/drop_action_taken.py), [ActOnDropArtifactErrorBody](aicontentdrop_com/errors/act_on_drop_artifact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropActionTaken](aicontentdrop_com/models/drop_action_taken.py)</code> -- The action was taken: the drop, the step it added, and the action as it was offered.

**On `Failure`**: `error` is <code>[ActOnDropArtifactErrorBody](aicontentdrop_com/errors/act_on_drop_artifact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def analyze_reference(file: FileInput, *, x_acd_reference_wait_ms: int | None = 55000, rights: str | None = None, context: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReferenceReady, AnalyzeReferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read an image or a clip the caller has the rights to into words: a summary, the shots, the cast, the look, any lines, and a reference class with a confidence. Send the file as multipart `file`, or JSON with a public https `url`; a video needs `rights`. Costs no credits; each account has a daily number of reference reads, and a 429 `analysis_cap` says when they start again. The media is never returned and never linked: it is held privately for this account while it is read, the file itself is deleted once it is read, and only the words are kept; GET /v1/engine/references/{id} reads them back. A file whose reading failed is held for the one free re-read a drop's own step may make, then deleted. An image, or a clip of up to 30 seconds, is read while the request waits (up to 55 seconds, or the `X-ACD-Reference-Wait-Ms` the caller sent) and answered 200 with the words; a reading that outlasts the wait is answered 202 `analyzing` and finishes on its own. A clip longer than 30 seconds is stored, answered 202 `analyzing` at once, and read in the background: GET /v1/engine/references/{id} reaches `ready`, or `failed` with `error_message`, by itself. A drop started from it in the meantime waits for that reading as its first step, and reads the clip itself if the background reading was lost; either way the day's read is the one this call took. The day's read is taken only when its reading starts, after the file is checked and stored: every refusal before that point (a gate, a 400, 413 or 415, a clip refused at its probe, a 503) uses none of the day's reads. To make something from it, send the first message to POST /v1/engine/chat with `brief.reference` set to `{"kind": "upload", "url": }`. POST /v1/engine/references is the same call. Four gates answer before any of the body is read, in this order: 403 `vision_unavailable` (reading references is not open on this account), 429 `analysis_cap` (no reads left today; looked at, not taken), 503 `reference_busy` with `Retry-After` (every intake place is taken), and 403 `insufficient_scope` (an API key without `canvas:write`, because a reference is stored on the account). Then the first bytes of a file or a link's body are checked against the type it was sent as, and a mismatch is 415 `unsupported_type`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.analyze_reference(
    Path("path/to/file.bin"), x_acd_reference_wait_ms=25000, rights="{\"basis\":\"own_work\",\"confirmed\":true}"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceReady
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeReferenceErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.analyze_reference(
    Path("path/to/file.bin"), x_acd_reference_wait_ms=25000, rights="{\"basis\":\"own_work\",\"confirmed\":true}"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceReady
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnalyzeReferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file</code> | <code>FileInput</code> | The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file. |
| <code>x_acd_reference_wait_ms</code> | <code>int \| None</code> | How long to hold the request for the reading of an image or a clip of up to 30 seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait ends first the answer is 202 `analyzing` and the reading finishes on its own. A clip longer than 30 seconds is answered 202 at once, whatever this says.<br>**Default**: <code>55000</code> |
| <code>rights</code> | <code>str \| None</code> | The rights declaration as JSON text, `{"basis": "own_work", "confirmed": true}`, where `basis` is `own_work`, `licensed` or `permission`. Required for a video.<br>**Default**: <code>None</code> |
| <code>context</code> | <code>str \| None</code> | Optional: the caller's own words about the reference.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[ReferenceReady](aicontentdrop_com/models/reference_ready.py), [AnalyzeReferenceErrorBody](aicontentdrop_com/errors/analyze_reference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReferenceReady](aicontentdrop_com/models/reference_ready.py)</code> -- Stored and read: the words, the class and its confidence.

**On `Failure`**: `error` is <code>[AnalyzeReferenceErrorBody](aicontentdrop_com/errors/analyze_reference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[V1EngineAnalyzeResponse](aicontentdrop_com/models/unions/v1_engine_analyze_response.py)</code> |
| 401 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 403, 408, 413, 415, 503 | <code>[ReferenceErrorModel](aicontentdrop_com/models/reference_error_model.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| 429 | <code>[V1EngineAnalyzeResponseAnalyzeReference](aicontentdrop_com/models/unions/v1_engine_analyze_response_analyze_reference.py)</code> |
| 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def answer_drop(id_: UUID, body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, AnswerDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Answer the short questions a drop asked before it can plan, keyed by the question ids it gave. The answers are folded into the brief and the turn continues in the background, so this returns as soon as the drop has taken them rather than holding the request open; read the drop again, or attach to its stream, for what happens next.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.answer_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsAnswerRequest(answers={"key": "some example string"})
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnswerDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.answer_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsAnswerRequest(answers={"key": "some example string"})
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AnswerDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>body</code> | <code>[V1EngineRunsAnswerRequest](aicontentdrop_com/models/v1_engine_runs_answer_request.py) \| [V1EngineRunsAnswerRequestDict](aicontentdrop_com/models/v1_engine_runs_answer_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [AnswerDropErrorBody](aicontentdrop_com/errors/answer_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The answers were taken and the drop is working again.

**On `Failure`**: `error` is <code>[AnswerDropErrorBody](aicontentdrop_com/errors/answer_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def approve_drop_spend(id_: UUID, body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropApproved, ApproveDropSpendErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Answer the decision a drop is waiting on. This is the ONLY endpoint that lets a drop charge credits: pass the `task_id` and `quote_id` exactly as the drop gives them in `pending_approval`, with decision `approve` to let that one step run or `decline` to cancel it. The quote fixes the credit ceiling, credits are charged only if the step succeeds, and approving the same quote twice does nothing the second time. A quote that is not the one on the step is refused, and so is one whose price has lapsed — in that case nothing is released and the engine prices the step again by itself, so read the drop for the new `quote_id`. Approving needs an API key with the `generations:create` scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.approve_drop_spend(
    UUID("00000000-0000-0000-0000-000000000000"),
    V1EngineRunsApproveRequest(task_id=UUID("00000000-0000-0000-0000-000000000000"), quote_id="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropApproved
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApproveDropSpendErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.approve_drop_spend(
    UUID("00000000-0000-0000-0000-000000000000"),
    V1EngineRunsApproveRequest(task_id=UUID("00000000-0000-0000-0000-000000000000"), quote_id="some example string"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropApproved
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApproveDropSpendErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>body</code> | <code>[V1EngineRunsApproveRequest](aicontentdrop_com/models/v1_engine_runs_approve_request.py) \| [V1EngineRunsApproveRequestDict](aicontentdrop_com/models/v1_engine_runs_approve_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropApproved](aicontentdrop_com/models/drop_approved.py), [ApproveDropSpendErrorBody](aicontentdrop_com/errors/approve_drop_spend_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropApproved](aicontentdrop_com/models/drop_approved.py)</code> -- The decision was recorded. On approve the step runs in the background; on decline it is cancelled and nothing is charged.

**On `Failure`**: `error` is <code>[ApproveDropSpendErrorBody](aicontentdrop_com/errors/approve_drop_spend_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def ask_drop(body: V1EngineChatRequest | V1EngineChatRequestDict, *, x_acd_wait_ms: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropTurn, AskDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Say the next thing to a drop and get its answer with everything it has made. This is the only verb the drop needs: research, concepts, a storyboard, a board, a render or a scheduled post are all asked for in words, and the engine picks the phase itself. Without a `run_id` a new drop is started from the message. Asking costs no credits; starting a drop this way needs the Professional plan or higher (402 `PLAN_REQUIRED`), every message is counted per account per day (429 `DAILY_LIMIT`), and a step that would charge stops for POST /v1/engine/runs/{id}/approve and shows up as `pending_approval`. Send `Accept: application/json` for one settled turn; the default is a stream (see the tag description). A turn that outlives the wait comes back 202 as still working and keeps going; send `X-ACD-Wait-Ms` to be answered inside your own client's timeout, then follow the drop with GET /v1/engine/runs/{id}. To start from a reference, read it first with POST /v1/engine/analyze, then send the first message with `brief.reference: {"kind": "upload", "url": }`; add `brief.reference_class` to choose the class yourself. The drop takes the reading as its first step, at no charge; sending `brief.reference_facts` (the `facts` it answered) skips that step. Both `brief.reference_class` and `brief.reference_facts` are dropped while reference reading is off for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.ask_drop(
    V1EngineChatRequest(message="some example string"), x_acd_wait_ms=40000
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropTurn
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.ask_drop(
    V1EngineChatRequest(message="some example string"), x_acd_wait_ms=40000
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropTurn
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AskDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1EngineChatRequest](aicontentdrop_com/models/v1_engine_chat_request.py) \| [V1EngineChatRequestDict](aicontentdrop_com/models/v1_engine_chat_request.py)</code> | The request body. |
| <code>x_acd_wait_ms</code> | <code>int \| None</code> | With `Accept: application/json`, how long to hold the request for the turn to settle, in milliseconds counted from when the request arrives. Clamped to 5000-110000; without it the route holds a turn for 110 seconds. When the wait ends first the answer is 202 and the turn keeps going; nothing is cancelled. Ignored on a stream.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropTurn](aicontentdrop_com/models/drop_turn.py), [AskDropErrorBody](aicontentdrop_com/errors/ask_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropTurn](aicontentdrop_com/models/drop_turn.py)</code> -- The turn settled. `next_step` says what to do with what came back.

**On `Failure`**: `error` is <code>[AskDropErrorBody](aicontentdrop_com/errors/ask_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 500, 503 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| 429 | <code>[V1EngineChatResponse](aicontentdrop_com/models/unions/v1_engine_chat_response.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_reference(file: FileInput, *, x_acd_reference_wait_ms: int | None = 55000, rights: str | None = None, context: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReferenceReady, CreateReferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The same call as POST /v1/engine/analyze (analyzeReference), under the resource name that GET /v1/engine/references/{id} reads back. Both take the same body and give the same answers: an image or a clip the caller has the rights to, read into words at no credit cost, with the media never returned; the file itself is deleted once it is read, and only the words are kept.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.create_reference(
    Path("path/to/file.bin"), x_acd_reference_wait_ms=25000, rights="{\"basis\":\"own_work\",\"confirmed\":true}"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceReady
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReferenceErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.create_reference(
    Path("path/to/file.bin"), x_acd_reference_wait_ms=25000, rights="{\"basis\":\"own_work\",\"confirmed\":true}"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceReady
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file</code> | <code>FileInput</code> | The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file. |
| <code>x_acd_reference_wait_ms</code> | <code>int \| None</code> | How long to hold the request for the reading of an image or a clip of up to 30 seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait ends first the answer is 202 `analyzing` and the reading finishes on its own. A clip longer than 30 seconds is answered 202 at once, whatever this says.<br>**Default**: <code>55000</code> |
| <code>rights</code> | <code>str \| None</code> | The rights declaration as JSON text, `{"basis": "own_work", "confirmed": true}`, where `basis` is `own_work`, `licensed` or `permission`. Required for a video.<br>**Default**: <code>None</code> |
| <code>context</code> | <code>str \| None</code> | Optional: the caller's own words about the reference.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[ReferenceReady](aicontentdrop_com/models/reference_ready.py), [CreateReferenceErrorBody](aicontentdrop_com/errors/create_reference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReferenceReady](aicontentdrop_com/models/reference_ready.py)</code> -- Stored and read: the words, the class and its confidence.

**On `Failure`**: `error` is <code>[CreateReferenceErrorBody](aicontentdrop_com/errors/create_reference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[V1EngineReferencesResponse](aicontentdrop_com/models/unions/v1_engine_references_response.py)</code> |
| 401 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 403, 408, 413, 415, 503 | <code>[ReferenceErrorModel](aicontentdrop_com/models/reference_error_model.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| 429 | <code>[V1EngineReferencesResponseCreateReference](aicontentdrop_com/models/unions/v1_engine_references_response_create_reference.py)</code> |
| 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropDeleted, DeleteDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete one drop and its transcript. Artifacts already delivered elsewhere — a board, a finished render — are not touched. Credits already charged are not affected either; there is nothing to give back, because a step only charges once it has succeeded. A drop with a paid episode or recreation still running is refused with 409 `EPISODE_IN_PROGRESS` or `RECREATION_IN_PROGRESS`: stop it first, then delete it once that has ended.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.delete_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDeleted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.delete_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDeleted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropDeleted](aicontentdrop_com/models/drop_deleted.py), [DeleteDropErrorBody](aicontentdrop_com/errors/delete_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropDeleted](aicontentdrop_com/models/drop_deleted.py)</code> -- The drop was deleted.

**On `Failure`**: `error` is <code>[DeleteDropErrorBody](aicontentdrop_com/errors/delete_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropDetail, GetDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read one drop in full: its phase and status, everything it has made keyed by kind, the decision it is waiting on if any, its board link, and its own narration of the work. Costs no credits. Call this to poll while a drop is running — the decision it is waiting on is the `waiting_approval` task in `tasks` together with its quote in `run.entities.quotes`. Each finished video, image or ad may carry `review` (a score, a verdict, reasons and notes) and, on this read only, the `actions` it offers; a retry the review proposed is a `waiting_approval` task whose `retry_of` names the step it makes again. The brief at `run.entities.brief.current` carries what a reference showed (`reference_class`, `reference_facts`) and the Director's notes the drop planned with (`director_notes`).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.get_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDetail
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.get_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDetail
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropDetail](aicontentdrop_com/models/drop_detail.py), [GetDropErrorBody](aicontentdrop_com/errors/get_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropDetail](aicontentdrop_com/models/drop_detail.py)</code> -- The drop, its transcript and its steps.

**On `Failure`**: `error` is <code>[GetDropErrorBody](aicontentdrop_com/errors/get_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reference(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReferenceRead, GetReferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read what was seen in one stored reference, in words only: its kind, whether the reading is still going (`analyzing`), done (`ready`) or did not finish (`failed`, with `error_message`), the reference class with its confidence, and the facts. The media itself is never returned (the file itself is deleted once it is read, and only the words are kept), and only the account that stored it can read it. Costs no credits. After a 202 from POST /v1/engine/analyze, poll it every 5 seconds: the reading finishes in the background, a clip longer than 30 seconds included, and the status reaches `ready` or `failed` by itself.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.get_reference(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceRead
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.get_reference(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReferenceRead
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The `reference_id` from POST /v1/engine/analyze. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[ReferenceRead](aicontentdrop_com/models/reference_read.py), [GetReferenceErrorBody](aicontentdrop_com/errors/get_reference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReferenceRead](aicontentdrop_com/models/reference_read.py)</code> -- The words read from the reference so far.

**On `Failure`**: `error` is <code>[GetReferenceErrorBody](aicontentdrop_com/errors/get_reference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def interject_drop(id_: UUID, body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, InterjectDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a line to a drop that is already working, to steer the step in flight instead of waiting for it to finish. It is recorded on the transcript for the next turn to read rather than written to the drop, so it never fights the work in progress. A drop that has finished takes no more lines.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.interject_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsInterjectRequest(text="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InterjectDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.interject_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsInterjectRequest(text="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InterjectDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>body</code> | <code>[V1EngineRunsInterjectRequest](aicontentdrop_com/models/v1_engine_runs_interject_request.py) \| [V1EngineRunsInterjectRequestDict](aicontentdrop_com/models/v1_engine_runs_interject_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [InterjectDropErrorBody](aicontentdrop_com/errors/interject_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The line was recorded.

**On `Failure`**: `error` is <code>[InterjectDropErrorBody](aicontentdrop_com/errors/interject_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_drops(*, limit: int | None = None, before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropList, ListDropsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the account's drops, newest first: id, title, goal, phase, status, credits charged so far and the board each one builds on. Costs no credits. Start here to pick up a drop from an earlier session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.list_drops()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDropsErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.list_drops()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDropsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | How many to return, 1-100. Defaults to the server's page size.<br>**Default**: <code>None</code> |
| <code>before</code> | <code>RFC3339DateTime \| None</code> | Return drops updated before this timestamp, for paging.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropList](aicontentdrop_com/models/drop_list.py), [ListDropsErrorBody](aicontentdrop_com/errors/list_drops_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropList](aicontentdrop_com/models/drop_list.py)</code> -- The account's drops, newest first.

**On `Failure`**: `error` is <code>[ListDropsErrorBody](aicontentdrop_com/errors/list_drops_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lanes(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropLanes, ListLanesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List every recipe a drop can follow, as this account may use it today: its name, whether it is open, why not when it is closed, and the running times it serves. The same answer says whether this account may start drops at all, and which optional parts are on for it: `features.reference_intake` (POST /v1/engine/analyze answers) and `features.judge` (finished pieces are reviewed). Costs no credits and grants nothing: every write checks again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.list_lanes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropLanes
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLanesErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.list_lanes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropLanes
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLanesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropLanes](aicontentdrop_com/models/drop_lanes.py), [ListLanesErrorBody](aicontentdrop_com/errors/list_lanes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropLanes](aicontentdrop_com/models/drop_lanes.py)</code> -- The recipes, this account's access, and the parts that are on for it.

**On `Failure`**: `error` is <code>[ListLanesErrorBody](aicontentdrop_com/errors/list_lanes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def propose_drop(body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropProposal, ProposeDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read one pasted product page and propose the fields a drop would start from. No drop is created and no credits move: the answer is a proposal to edit and then start from, so a wrong link leaves nothing behind. `confidence` carries a number for every field that was judged, including the ones that did not clear their threshold — a field with a number and no value means the page was read and no option won. A browser can ask for the same answer as `text/event-stream` (named events `live`, `proposal`, `refused`); without that Accept the answer is this JSON.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.propose_drop(V1EngineRunsProposeRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropProposal
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProposeDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.propose_drop(V1EngineRunsProposeRequest(url="https://example.com"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropProposal
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProposeDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1EngineRunsProposeRequest](aicontentdrop_com/models/v1_engine_runs_propose_request.py) \| [V1EngineRunsProposeRequestDict](aicontentdrop_com/models/v1_engine_runs_propose_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropProposal](aicontentdrop_com/models/drop_proposal.py), [ProposeDropErrorBody](aicontentdrop_com/errors/propose_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropProposal](aicontentdrop_com/models/drop_proposal.py)</code> -- Fields read from the page, for a person to confirm.

**On `Failure`**: `error` is <code>[ProposeDropErrorBody](aicontentdrop_com/errors/propose_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 422, 500, 503 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| 429 | <code>[V1EngineRunsProposeResponse](aicontentdrop_com/models/unions/v1_engine_runs_propose_response.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_reference_class(id_: UUID, body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, SetReferenceClassErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Change the reference class of a drop made from a reference, when the reading got it wrong. It is written on the drop's brief and steers what is planned next; the facts stay as they were read and nothing already made changes. Costs no credits. While reading references is not open on this account it answers 403 `vision_unavailable` before the body is read, and nothing changes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.set_reference_class(
    UUID("00000000-0000-0000-0000-000000000000"),
    V1EngineRunsReferenceClassRequest(reference_class=ReferenceClass.CEL_ANIME),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetReferenceClassErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.set_reference_class(
    UUID("00000000-0000-0000-0000-000000000000"),
    V1EngineRunsReferenceClassRequest(reference_class=ReferenceClass.CEL_ANIME),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetReferenceClassErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>body</code> | <code>[V1EngineRunsReferenceClassRequest](aicontentdrop_com/models/v1_engine_runs_reference_class_request.py) \| [V1EngineRunsReferenceClassRequestDict](aicontentdrop_com/models/v1_engine_runs_reference_class_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [SetReferenceClassErrorBody](aicontentdrop_com/errors/set_reference_class_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The drop after the change.

**On `Failure`**: `error` is <code>[SetReferenceClassErrorBody](aicontentdrop_com/errors/set_reference_class_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 403 | <code>[ReferenceErrorModel](aicontentdrop_com/models/reference_error_model.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def share_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropShare, ShareDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turn one drop into a page anyone holding the link can read. The token is the only authorisation on that page, which is why it is not the drop's id. Idempotent on purpose: asking twice returns the same link rather than retiring the one already sent. The page itself is never indexed and never cached. The page carries what the drop made, each piece's score and the Director's notes; of a reference, only where the material came from, never the reference's class or its facts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.share_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropShare
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.share_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropShare
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ShareDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropShare](aicontentdrop_com/models/drop_share.py), [ShareDropErrorBody](aicontentdrop_com/errors/share_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropShare](aicontentdrop_com/models/drop_share.py)</code> -- The link for this drop.

**On `Failure`**: `error` is <code>[ShareDropErrorBody](aicontentdrop_com/errors/share_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_drop(body: V1EngineRunsRequest | V1EngineRunsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, StartDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Open a drop: one piece of work that can carry a brief from research through concepts, a plan, generation and assembly. Give it the goal in a sentence. Starting one only opens it and costs no credits: nothing is planned until the brief is sent to POST /v1/engine/chat with this drop's `run_id`, which begins the planning. Opening a drop needs the Professional plan or higher (402 `PLAN_REQUIRED`) and is counted per account per day (429 `DAILY_LIMIT`). The drop may ask clarifying questions before it plans, and every step that would charge credits waits for POST /v1/engine/runs/{id}/approve. This endpoint takes no brief and is unchanged by the reference flow: to start from a reference, send the first message to POST /v1/engine/chat with `brief.reference` instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.start_drop(V1EngineRunsRequest(goal="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.start_drop(V1EngineRunsRequest(goal="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1EngineRunsRequest](aicontentdrop_com/models/v1_engine_runs_request.py) \| [V1EngineRunsRequestDict](aicontentdrop_com/models/v1_engine_runs_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [StartDropErrorBody](aicontentdrop_com/errors/start_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The drop was created. Nothing has run and nothing was charged.

**On `Failure`**: `error` is <code>[StartDropErrorBody](aicontentdrop_com/errors/start_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| 429 | <code>[V1EngineRunsResponse](aicontentdrop_com/models/unions/v1_engine_runs_response.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, StopDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop a drop and cancel everything it has not started. A step already in flight is left to finish rather than killed: it records what it made, and it is the only thing that can still charge, once and only if it succeeds. Nothing else on the drop starts after this. Stop never answers 409; when the drop is too busy to stop it answers 503 `STOP_BUSY` with nothing cancelled, and pressing Stop again a second later works.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.stop_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.stop_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [StopDropErrorBody](aicontentdrop_com/errors/stop_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The drop was stopped.

**On `Failure`**: `error` is <code>[StopDropErrorBody](aicontentdrop_com/errors/stop_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500, 503 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unshare_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropDeleted, UnshareDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revoke the public link. This deletes the address rather than a permission, so a link someone kept resolves to exactly the same answer as a token that was never minted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.unshare_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDeleted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.unshare_drop(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropDeleted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnshareDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropDeleted](aicontentdrop_com/models/drop_deleted.py), [UnshareDropErrorBody](aicontentdrop_com/errors/unshare_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropDeleted](aicontentdrop_com/models/drop_deleted.py)</code> -- The link was revoked.

**On `Failure`**: `error` is <code>[UnshareDropErrorBody](aicontentdrop_com/errors/unshare_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_drop(id_: UUID, body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DropRunEnvelope, UpdateDropErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Change a drop's title or its credit ceiling. `revision` is required and must be the one the drop currently carries, so two writers cannot silently overwrite each other. Raising `budget_credits` also puts back the steps the old ceiling was holding: they are priced and judged again against the new number on the next claim, which grants nothing by itself.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.drops.with_raw_response.update_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsRequestUpdateDrop(revision=1)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDropErrorBody
```

**Async**

```python
result = await async_client.drops.with_raw_response.update_drop(
    UUID("00000000-0000-0000-0000-000000000000"), V1EngineRunsRequestUpdateDrop(revision=1)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DropRunEnvelope
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDropErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs. |
| <code>body</code> | <code>[V1EngineRunsRequestUpdateDrop](aicontentdrop_com/models/v1_engine_runs_request_update_drop.py) \| [V1EngineRunsRequestUpdateDropDict](aicontentdrop_com/models/v1_engine_runs_request_update_drop.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py), [UpdateDropErrorBody](aicontentdrop_com/errors/update_drop_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DropRunEnvelope](aicontentdrop_com/models/drop_run_envelope.py)</code> -- The drop after the change.

**On `Failure`**: `error` is <code>[UpdateDropErrorBody](aicontentdrop_com/errors/update_drop_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 500 | <code>[DropError](aicontentdrop_com/models/drop_error.py)</code> |
| 401, 429 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| 404 | <code>[DropNotFound](aicontentdrop_com/models/unions/drop_not_found.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ModelsApi

> Source: [ModelsApi](aicontentdrop_com/apis/models_api.py)

<details>
<summary><code>def estimate_cost_batch(body: V1ModelsCostRequest | V1ModelsCostRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1ModelsCostResponseEstimateCostBatch, EstimateCostBatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Quote up to 50 model/quantity pairs in one request. Read-only — it never starts a generation. An agent planning a batch would otherwise loop the single-model endpoint and spend its rate-limit budget on arithmetic. A bad line returns a per-item error instead of failing the whole batch.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.estimate_cost_batch(
    V1ModelsCostRequest(items=[Item(model_id="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsCostResponseEstimateCostBatch
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateCostBatchErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.estimate_cost_batch(
    V1ModelsCostRequest(items=[Item(model_id="some example string")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsCostResponseEstimateCostBatch
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateCostBatchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1ModelsCostRequest](aicontentdrop_com/models/v1_models_cost_request.py) \| [V1ModelsCostRequestDict](aicontentdrop_com/models/v1_models_cost_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1ModelsCostResponseEstimateCostBatch](aicontentdrop_com/models/v1_models_cost_response_estimate_cost_batch.py), [EstimateCostBatchErrorBody](aicontentdrop_com/errors/estimate_cost_batch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1ModelsCostResponseEstimateCostBatch](aicontentdrop_com/models/v1_models_cost_response_estimate_cost_batch.py)</code> -- Per-item quotes plus the batch total

**On `Failure`**: `error` is <code>[EstimateCostBatchErrorBody](aicontentdrop_com/errors/estimate_cost_batch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def estimate_model_cost(id_: str, *, quantity: int | None = 1, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1ModelsCostResponse, EstimateModelCostErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Quote the credit cost of one or more generations with a model before committing. Dashed IDs are normalized to underscores. No API key required; sending one is accepted and simply identifies the caller.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.estimate_model_cost("kling_3_0")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsCostResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateModelCostErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.estimate_model_cost("kling_3_0")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsCostResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EstimateModelCostErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Model ID, e.g. kling_3_0 |
| <code>quantity</code> | <code>int \| None</code> | Number of generations to quote<br>**Default**: <code>1</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1ModelsCostResponse](aicontentdrop_com/models/v1_models_cost_response.py), [EstimateModelCostErrorBody](aicontentdrop_com/errors/estimate_model_cost_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1ModelsCostResponse](aicontentdrop_com/models/v1_models_cost_response.py)</code> -- Cost estimate

**On `Failure`**: `error` is <code>[EstimateModelCostErrorBody](aicontentdrop_com/errors/estimate_model_cost_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_models(*, type_: TypeOrStr | None = Type.VIDEO, max_credits: float | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1ModelsResponse, ListModelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every generation model available on the platform with its flat per-generation credit cost. Model IDs use underscores (e.g. `kling_3_0`, `veo_3_fast`); dashed forms are accepted everywhere and normalized. No API key required; sending one is accepted and simply identifies the caller.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.list_models()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListModelsErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.list_models()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1ModelsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListModelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>[TypeOrStr](aicontentdrop_com/models/enums/type.py) \| None</code> | Catalogue to list<br>**Default**: <code>Type.VIDEO</code> |
| <code>max_credits</code> | <code>float \| None</code> | Only models costing at most this many credits per generation<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1ModelsResponse](aicontentdrop_com/models/v1_models_response.py), [ListModelsErrorBody](aicontentdrop_com/errors/list_models_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1ModelsResponse](aicontentdrop_com/models/v1_models_response.py)</code> -- Model catalogue

**On `Failure`**: `error` is <code>[ListModelsErrorBody](aicontentdrop_com/errors/list_models_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_plans(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Plans, ListPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Subscription plans with their monthly price and credit allocation, the one-time top-up packs, and the free tier, derived from the same constants checkout bills against. No API key required. Use this instead of scraping the pricing page, and /v1/models for what a credit buys on each model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.list_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Plans
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlansErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.list_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Plans
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[Plans](aicontentdrop_com/models/plans.py), [ListPlansErrorBody](aicontentdrop_com/errors/list_plans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Plans](aicontentdrop_com/models/plans.py)</code> -- Plans and prices

**On `Failure`**: `error` is <code>[ListPlansErrorBody](aicontentdrop_com/errors/list_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Generation

> Source: [Generation](aicontentdrop_com/apis/generation.py)

<details>
<summary><code>def generate_image(body: V1GenerateImageRequest | V1GenerateImageRequestDict, *, sandbox: SandboxOrStr | None = None, x_sandbox: XSandboxOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenerationAccepted, GenerateImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates an image. Same authentication, billing, and error conventions as video generation. Model IDs come from GET /v1/models?type=image.

**Async contract:** returns 202 with a `Location` header pointing at the poll URL; poll every ~5 seconds until `status` is `completed` or `failed`. **Idempotency:** send `Idempotency-Key` so a retry cannot double-charge. **Sandbox:** send `X-Sandbox: true` to rehearse without spending credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generation.with_raw_response.generate_image(
    V1GenerateImageRequest(prompt="some example string"),
    x_sandbox=XSandbox.TRUE,
    idempotency_key="9f1c2b7e-0f2a-4e0b-9a1e-3c9f5d2b7a10",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerationAccepted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateImageErrorBody
```

**Async**

```python
result = await async_client.generation.with_raw_response.generate_image(
    V1GenerateImageRequest(prompt="some example string"),
    x_sandbox=XSandbox.TRUE,
    idempotency_key="9f1c2b7e-0f2a-4e0b-9a1e-3c9f5d2b7a10",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerationAccepted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1GenerateImageRequest](aicontentdrop_com/models/v1_generate_image_request.py) \| [V1GenerateImageRequestDict](aicontentdrop_com/models/v1_generate_image_request.py)</code> | The request body. |
| <code>sandbox</code> | <code>[SandboxOrStr](aicontentdrop_com/models/enums/sandbox.py) \| None</code> | Query-parameter form of the X-Sandbox header, for clients that cannot set headers.<br>**Default**: <code>None</code> |
| <code>x_sandbox</code> | <code>[XSandboxOrStr](aicontentdrop_com/models/enums/x_sandbox.py) \| None</code> | Send `true` to rehearse this call. Returns a synthetic completed generation: no provider call, no credits, no history row. Validation still runs. Works without an API key, so the response shape is observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Client-generated key (max 200 characters). A retry with the same key returns the FIRST response instead of starting a second generation. The same key with a different body is a 409. Keys are retained 24 hours.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[GenerationAccepted](aicontentdrop_com/models/generation_accepted.py), [GenerateImageErrorBody](aicontentdrop_com/errors/generate_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenerationAccepted](aicontentdrop_com/models/generation_accepted.py)</code> -- Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

**On `Failure`**: `error` is <code>[GenerateImageErrorBody](aicontentdrop_com/errors/generate_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409 | <code>[GenerationError](aicontentdrop_com/models/generation_error.py)</code> |
| 401, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_video(body: V1GenerateVideoRequest | V1GenerateVideoRequestDict, *, sandbox: SandboxOrStr | None = None, x_sandbox: XSandboxOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GenerationAccepted, GenerateVideoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a video generation and returns immediately with status `generating`. Poll GET /v1/videos/{id} (every ~5 seconds) until status is `completed` (video_url populated) or `failed`. Credits are deducted only on success. This endpoint shares its implementation with the website, so safety checks, model fallback, and credit accounting are identical; its error shape is `{"error": ""}`.

**Async contract:** returns 202 with a `Location` header pointing at the poll URL; poll every ~5 seconds until `status` is `completed` or `failed`. **Idempotency:** send `Idempotency-Key` so a retry cannot double-charge. **Sandbox:** send `X-Sandbox: true` to rehearse without spending credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generation.with_raw_response.generate_video(
    V1GenerateVideoRequest(prompt="some example string"),
    x_sandbox=XSandbox.TRUE,
    idempotency_key="9f1c2b7e-0f2a-4e0b-9a1e-3c9f5d2b7a10",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerationAccepted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateVideoErrorBody
```

**Async**

```python
result = await async_client.generation.with_raw_response.generate_video(
    V1GenerateVideoRequest(prompt="some example string"),
    x_sandbox=XSandbox.TRUE,
    idempotency_key="9f1c2b7e-0f2a-4e0b-9a1e-3c9f5d2b7a10",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GenerationAccepted
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateVideoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1GenerateVideoRequest](aicontentdrop_com/models/v1_generate_video_request.py) \| [V1GenerateVideoRequestDict](aicontentdrop_com/models/v1_generate_video_request.py)</code> | The request body. |
| <code>sandbox</code> | <code>[SandboxOrStr](aicontentdrop_com/models/enums/sandbox.py) \| None</code> | Query-parameter form of the X-Sandbox header, for clients that cannot set headers.<br>**Default**: <code>None</code> |
| <code>x_sandbox</code> | <code>[XSandboxOrStr](aicontentdrop_com/models/enums/x_sandbox.py) \| None</code> | Send `true` to rehearse this call. Returns a synthetic completed generation: no provider call, no credits, no history row. Validation still runs. Works without an API key, so the response shape is observable before a credential exists. Documented at https://aicontentdrop.com/docs/sandbox.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Client-generated key (max 200 characters). A retry with the same key returns the FIRST response instead of starting a second generation. The same key with a different body is a 409. Keys are retained 24 hours.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[GenerationAccepted](aicontentdrop_com/models/generation_accepted.py), [GenerateVideoErrorBody](aicontentdrop_com/errors/generate_video_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GenerationAccepted](aicontentdrop_com/models/generation_accepted.py)</code> -- Accepted. Poll GET /v1/videos/{id} until status is completed or failed.

**On `Failure`**: `error` is <code>[GenerateVideoErrorBody](aicontentdrop_com/errors/generate_video_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 409 | <code>[GenerationError](aicontentdrop_com/models/generation_error.py)</code> |
| 401, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_video(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Video, GetVideoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The polling half of submit-and-poll. status moves generating → completed (video_url populated) or → failed (error_message populated). Videos owned by other accounts read as 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generation.with_raw_response.get_video("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Video
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVideoErrorBody
```

**Async**

```python
result = await async_client.generation.with_raw_response.get_video("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Video
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVideoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[Video](aicontentdrop_com/models/video.py), [GetVideoErrorBody](aicontentdrop_com/errors/get_video_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Video](aicontentdrop_com/models/video.py)</code> -- Video record

**On `Failure`**: `error` is <code>[GetVideoErrorBody](aicontentdrop_com/errors/get_video_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_videos(*, limit: int | None = 20, cursor: str | None = None, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1VideosResponse, ListVideosErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Recent video generations for the account, newest first. Page by following `next_cursor` until it is null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.generation.with_raw_response.list_videos()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1VideosResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVideosErrorBody
```

**Async**

```python
result = await async_client.generation.with_raw_response.list_videos()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1VideosResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVideosErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Value sent with the request.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from a previous response`s `next_cursor`. Preferred over offset: stable while the list grows.<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Legacy offset paging. Kept for existing clients; prefer `cursor`, which does not skip or duplicate rows when new generations arrive mid-scan.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](aicontentdrop_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](aicontentdrop_com/core/results.py)&#91;[V1VideosResponse](aicontentdrop_com/models/v1_videos_response.py), [ListVideosErrorBody](aicontentdrop_com/errors/list_videos_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1VideosResponse](aicontentdrop_com/models/v1_videos_response.py)</code> -- Video list

**On `Failure`**: `error` is <code>[ListVideosErrorBody](aicontentdrop_com/errors/list_videos_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429, 500 | <code>[Error](aicontentdrop_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](aicontentdrop_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

