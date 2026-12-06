<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authentication — operations

Accessor: `client.authentication` · Source: `aicontentdrop_com/apis/authentication.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authentication.initiate_signup

- **Route**: `POST /v1/auth/register`
- **Signature**: `def initiate_signup(body: V1AuthRegisterRequest | V1AuthRegisterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SignupInitiated`
- **Returns (raw)**: `ApiResult[SignupInitiated, InitiateSignupErrorBody]`
- **Error**: `InitiateSignupErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500, 502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1AuthRegisterRequest` | `aicontentdrop_com/models/v1_auth_register_request.py` |
| `V1AuthRegisterRequestDict` | `aicontentdrop_com/models/v1_auth_register_request.py` |
| `SignupInitiated` | `aicontentdrop_com/models/signup_initiated.py` |
| `InitiateSignupErrorBody` | `aicontentdrop_com/errors/initiate_signup_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

