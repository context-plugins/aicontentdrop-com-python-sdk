<!-- Generated file — do not edit; regenerated with the SDK. -->

# Batch — operations

Accessor: `client.batch` · Source: `aicontentdrop_com/apis/batch.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batch.run_batch

- **Route**: `POST /v1/batch`
- **Signature**: `def run_batch(body: V1BatchRequest | V1BatchRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `V1BatchResponse`
- **Returns (raw)**: `ApiResult[V1BatchResponse, RunBatchErrorBody]`
- **Error**: `RunBatchErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1BatchRequest` | `aicontentdrop_com/models/v1_batch_request.py` |
| `V1BatchRequestDict` | `aicontentdrop_com/models/v1_batch_request.py` |
| `V1BatchResponse` | `aicontentdrop_com/models/v1_batch_response.py` |
| `RunBatchErrorBody` | `aicontentdrop_com/errors/run_batch_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

