<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelsApi — operations

Accessor: `client.models_api` · Source: `aicontentdrop_com/apis/models_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.models_api.estimate_cost_batch

- **Route**: `POST /v1/models/cost`
- **Signature**: `def estimate_cost_batch(body: V1ModelsCostRequest | V1ModelsCostRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `V1ModelsCostResponseEstimateCostBatch`
- **Returns (raw)**: `ApiResult[V1ModelsCostResponseEstimateCostBatch, EstimateCostBatchErrorBody]`
- **Error**: `EstimateCostBatchErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1ModelsCostRequest` | `aicontentdrop_com/models/v1_models_cost_request.py` |
| `V1ModelsCostRequestDict` | `aicontentdrop_com/models/v1_models_cost_request.py` |
| `V1ModelsCostResponseEstimateCostBatch` | `aicontentdrop_com/models/v1_models_cost_response_estimate_cost_batch.py` |
| `EstimateCostBatchErrorBody` | `aicontentdrop_com/errors/estimate_cost_batch_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.models_api.estimate_model_cost

- **Route**: `GET /v1/models/{id}/cost`
- **Signature**: `def estimate_model_cost(id_: str, *, quantity: int | None = 1, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `quantity` — query
- **Returns (parsed)**: `V1ModelsCostResponse`
- **Returns (raw)**: `ApiResult[V1ModelsCostResponse, EstimateModelCostErrorBody]`
- **Error**: `EstimateModelCostErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1ModelsCostResponse` | `aicontentdrop_com/models/v1_models_cost_response.py` |
| `EstimateModelCostErrorBody` | `aicontentdrop_com/errors/estimate_model_cost_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.models_api.list_models

- **Route**: `GET /v1/models`
- **Signature**: `def list_models(*, type_: TypeOrStr | None = Type.VIDEO, max_credits: float | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type` · `max_credits` — query
- **Returns (parsed)**: `V1ModelsResponse`
- **Returns (raw)**: `ApiResult[V1ModelsResponse, ListModelsErrorBody]`
- **Error**: `ListModelsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `aicontentdrop_com/models/enums/type.py` |
| `V1ModelsResponse` | `aicontentdrop_com/models/v1_models_response.py` |
| `ListModelsErrorBody` | `aicontentdrop_com/errors/list_models_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.models_api.list_plans

- **Route**: `GET /v1/plans`
- **Signature**: `def list_plans(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Plans`
- **Returns (raw)**: `ApiResult[Plans, ListPlansErrorBody]`
- **Error**: `ListPlansErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Plans` | `aicontentdrop_com/models/plans.py` |
| `ListPlansErrorBody` | `aicontentdrop_com/errors/list_plans_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

