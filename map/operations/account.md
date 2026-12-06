<!-- Generated file — do not edit; regenerated with the SDK. -->

# Account — operations

Accessor: `client.account` · Source: `aicontentdrop_com/apis/account.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account.claim_agent_token

- **Route**: `POST /agent/auth/claim`
- **Signature**: `def claim_agent_token(body: AgentAuthClaimRequest | AgentAuthClaimRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgentTokenClaim`
- **Returns (raw)**: `ApiResult[AgentTokenClaim, ClaimAgentTokenErrorBody]`
- **Error**: `ClaimAgentTokenErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentAuthClaimRequest` | `aicontentdrop_com/models/agent_auth_claim_request.py` |
| `AgentAuthClaimRequestDict` | `aicontentdrop_com/models/agent_auth_claim_request.py` |
| `AgentTokenClaim` | `aicontentdrop_com/models/agent_token_claim.py` |
| `ClaimAgentTokenErrorBody` | `aicontentdrop_com/errors/claim_agent_token_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.account.get_account

- **Route**: `GET /v1/me`
- **Auth**: `api_key_auth`
- **Signature**: `def get_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `V1MeResponse`
- **Returns (raw)**: `ApiResult[V1MeResponse, GetAccountErrorBody]`
- **Error**: `GetAccountErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1MeResponse` | `aicontentdrop_com/models/v1_me_response.py` |
| `GetAccountErrorBody` | `aicontentdrop_com/errors/get_account_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.account.register_agent

- **Route**: `POST /agent/auth/register`
- **Signature**: `def register_agent(*, body: AgentAuthRegisterRequest | AgentAuthRegisterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgentRegistration`
- **Returns (raw)**: `ApiResult[AgentRegistration, RegisterAgentErrorBody]`
- **Error**: `RegisterAgentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentAuthRegisterRequest` | `aicontentdrop_com/models/agent_auth_register_request.py` |
| `AgentAuthRegisterRequestDict` | `aicontentdrop_com/models/agent_auth_register_request.py` |
| `AgentRegistration` | `aicontentdrop_com/models/agent_registration.py` |
| `RegisterAgentErrorBody` | `aicontentdrop_com/errors/register_agent_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.account.revoke_agent_token

- **Route**: `POST /agent/auth/revoke`
- **Signature**: `def revoke_agent_token(body: AgentAuthRevokeRequest | AgentAuthRevokeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgentAuthRevokeResponse`
- **Returns (raw)**: `ApiResult[AgentAuthRevokeResponse, RevokeAgentTokenErrorBody]`
- **Error**: `RevokeAgentTokenErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentAuthRevokeRequest` | `aicontentdrop_com/models/agent_auth_revoke_request.py` |
| `AgentAuthRevokeRequestDict` | `aicontentdrop_com/models/agent_auth_revoke_request.py` |
| `AgentAuthRevokeResponse` | `aicontentdrop_com/models/agent_auth_revoke_response.py` |
| `RevokeAgentTokenErrorBody` | `aicontentdrop_com/errors/revoke_agent_token_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

