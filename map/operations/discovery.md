<!-- Generated file — do not edit; regenerated with the SDK. -->

# Discovery — operations

Accessor: `client.discovery` · Source: `aicontentdrop_com/apis/discovery.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.discovery.ask_natural_language

- **Route**: `POST /ask`
- **Signature**: `def ask_natural_language(body: AskRequest | AskRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AskResponse`
- **Returns (raw)**: `ApiResult[AskResponse, AskNaturalLanguageErrorBody]`
- **Error**: `AskNaturalLanguageErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AskRequest` | `aicontentdrop_com/models/ask_request.py` |
| `AskRequestDict` | `aicontentdrop_com/models/ask_request.py` |
| `AskResponse` | `aicontentdrop_com/models/ask_response.py` |
| `AskNaturalLanguageErrorBody` | `aicontentdrop_com/errors/ask_natural_language_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.discovery.ask_natural_language_get

- **Route**: `GET /ask`
- **Signature**: `def ask_natural_language_get(query: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query
- **Returns (parsed)**: `AskResponse`
- **Returns (raw)**: `ApiResult[AskResponse, AskNaturalLanguageGetErrorBody]`
- **Error**: `AskNaturalLanguageGetErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AskResponse` | `aicontentdrop_com/models/ask_response.py` |
| `AskNaturalLanguageGetErrorBody` | `aicontentdrop_com/errors/ask_natural_language_get_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.discovery.get_agent_skills_index

- **Route**: `GET /.well-known/agent-skills/index.json`
- **Signature**: `def get_agent_skills_index(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AgentSkillsIndex`
- **Returns (raw)**: `ApiResult[AgentSkillsIndex, GetAgentSkillsIndexErrorBody]`
- **Error**: `GetAgentSkillsIndexErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentSkillsIndex` | `aicontentdrop_com/models/agent_skills_index.py` |
| `GetAgentSkillsIndexErrorBody` | `aicontentdrop_com/errors/get_agent_skills_index_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.discovery.get_api_index

- **Route**: `GET /v1`
- **Signature**: `def get_api_index(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `V1Response`
- **Returns (raw)**: `ApiResult[V1Response, GetApiIndexErrorBody]`
- **Error**: `GetApiIndexErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1Response` | `aicontentdrop_com/models/v1_response.py` |
| `GetApiIndexErrorBody` | `aicontentdrop_com/errors/get_api_index_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

