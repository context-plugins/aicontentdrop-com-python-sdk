<!-- Generated file — do not edit; regenerated with the SDK. -->

# Drops — operations

Accessor: `client.drops` · Source: `aicontentdrop_com/apis/drops.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.drops.act_on_drop_artifact

- **Route**: `POST /v1/engine/runs/{id}/actions/{actionId}`
- **Auth**: `api_key_auth`
- **Signature**: `def act_on_drop_artifact(id_: UUID, action_id: str, body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `action_id`, `body`
- **Params**: `id_` — path `id` · `action_id` — path `actionId` · `body` — JSON body
- **Returns (parsed)**: `DropActionTaken`
- **Returns (raw)**: `ApiResult[DropActionTaken, ActOnDropArtifactErrorBody]`
- **Error**: `ActOnDropArtifactErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 403, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsActionsRequest` | `aicontentdrop_com/models/v1_engine_runs_actions_request.py` |
| `V1EngineRunsActionsRequestDict` | `aicontentdrop_com/models/v1_engine_runs_actions_request.py` |
| `DropActionTaken` | `aicontentdrop_com/models/drop_action_taken.py` |
| `ActOnDropArtifactErrorBody` | `aicontentdrop_com/errors/act_on_drop_artifact_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.analyze_reference

- **Route**: `POST /v1/engine/analyze`
- **Auth**: `api_key_auth`
- **Signature**: `def analyze_reference(file: FileInput, *, x_acd_reference_wait_ms: int | None = 55000, rights: str | None = None, context: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `x_acd_reference_wait_ms` — header `X-ACD-Reference-Wait-Ms` · `file` — multipart file · `rights` — multipart field · `context` — multipart field
- **Returns (parsed)**: `ReferenceReady`
- **Returns (raw)**: `ApiResult[ReferenceReady, AnalyzeReferenceErrorBody]`
- **Error**: `AnalyzeReferenceErrorBody` — **Case A (typed)**
- **Error arms**: `V1EngineAnalyzeResponse` [400] · `Error` [401] · `ReferenceErrorModel` [403, 408, 413, 415, 503] · `DropNotFound` [404] · `V1EngineAnalyzeResponseAnalyzeReference` [429] · `DropError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferenceReady` | `aicontentdrop_com/models/reference_ready.py` |
| `AnalyzeReferenceErrorBody` | `aicontentdrop_com/errors/analyze_reference_error.py` |
| `V1EngineAnalyzeResponse` | `aicontentdrop_com/models/unions/v1_engine_analyze_response.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `ReferenceErrorModel` | `aicontentdrop_com/models/reference_error_model.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |
| `V1EngineAnalyzeResponseAnalyzeReference` | `aicontentdrop_com/models/unions/v1_engine_analyze_response_analyze_reference.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |

### client.drops.answer_drop

- **Route**: `POST /v1/engine/runs/{id}/answer`
- **Auth**: `api_key_auth`
- **Signature**: `def answer_drop(id_: UUID, body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, AnswerDropErrorBody]`
- **Error**: `AnswerDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 403, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsAnswerRequest` | `aicontentdrop_com/models/v1_engine_runs_answer_request.py` |
| `V1EngineRunsAnswerRequestDict` | `aicontentdrop_com/models/v1_engine_runs_answer_request.py` |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `AnswerDropErrorBody` | `aicontentdrop_com/errors/answer_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.approve_drop_spend

- **Route**: `POST /v1/engine/runs/{id}/approve`
- **Auth**: `api_key_auth`
- **Signature**: `def approve_drop_spend(id_: UUID, body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DropApproved`
- **Returns (raw)**: `ApiResult[DropApproved, ApproveDropSpendErrorBody]`
- **Error**: `ApproveDropSpendErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 403, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsApproveRequest` | `aicontentdrop_com/models/v1_engine_runs_approve_request.py` |
| `V1EngineRunsApproveRequestDict` | `aicontentdrop_com/models/v1_engine_runs_approve_request.py` |
| `DropApproved` | `aicontentdrop_com/models/drop_approved.py` |
| `ApproveDropSpendErrorBody` | `aicontentdrop_com/errors/approve_drop_spend_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.ask_drop

- **Route**: `POST /v1/engine/chat`
- **Auth**: `api_key_auth`
- **Signature**: `def ask_drop(body: V1EngineChatRequest | V1EngineChatRequestDict, *, x_acd_wait_ms: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_acd_wait_ms` — header `X-ACD-Wait-Ms` · `body` — JSON body
- **Returns (parsed)**: `DropTurn`
- **Returns (raw)**: `ApiResult[DropTurn, AskDropErrorBody]`
- **Error**: `AskDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 402, 403, 409, 500, 503] · `Error` [401] · `DropNotFound` [404] · `V1EngineChatResponse` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineChatRequest` | `aicontentdrop_com/models/v1_engine_chat_request.py` |
| `V1EngineChatRequestDict` | `aicontentdrop_com/models/v1_engine_chat_request.py` |
| `DropTurn` | `aicontentdrop_com/models/drop_turn.py` |
| `AskDropErrorBody` | `aicontentdrop_com/errors/ask_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |
| `V1EngineChatResponse` | `aicontentdrop_com/models/unions/v1_engine_chat_response.py` |

### client.drops.create_reference

- **Route**: `POST /v1/engine/references`
- **Auth**: `api_key_auth`
- **Signature**: `def create_reference(file: FileInput, *, x_acd_reference_wait_ms: int | None = 55000, rights: str | None = None, context: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file`
- **Params**: `x_acd_reference_wait_ms` — header `X-ACD-Reference-Wait-Ms` · `file` — multipart file · `rights` — multipart field · `context` — multipart field
- **Returns (parsed)**: `ReferenceReady`
- **Returns (raw)**: `ApiResult[ReferenceReady, CreateReferenceErrorBody]`
- **Error**: `CreateReferenceErrorBody` — **Case A (typed)**
- **Error arms**: `V1EngineReferencesResponse` [400] · `Error` [401] · `ReferenceErrorModel` [403, 408, 413, 415, 503] · `DropNotFound` [404] · `V1EngineReferencesResponseCreateReference` [429] · `DropError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferenceReady` | `aicontentdrop_com/models/reference_ready.py` |
| `CreateReferenceErrorBody` | `aicontentdrop_com/errors/create_reference_error.py` |
| `V1EngineReferencesResponse` | `aicontentdrop_com/models/unions/v1_engine_references_response.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `ReferenceErrorModel` | `aicontentdrop_com/models/reference_error_model.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |
| `V1EngineReferencesResponseCreateReference` | `aicontentdrop_com/models/unions/v1_engine_references_response_create_reference.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |

### client.drops.delete_drop

- **Route**: `DELETE /v1/engine/runs/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def delete_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DropDeleted`
- **Returns (raw)**: `ApiResult[DropDeleted, DeleteDropErrorBody]`
- **Error**: `DeleteDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropDeleted` | `aicontentdrop_com/models/drop_deleted.py` |
| `DeleteDropErrorBody` | `aicontentdrop_com/errors/delete_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.get_drop

- **Route**: `GET /v1/engine/runs/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DropDetail`
- **Returns (raw)**: `ApiResult[DropDetail, GetDropErrorBody]`
- **Error**: `GetDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropDetail` | `aicontentdrop_com/models/drop_detail.py` |
| `GetDropErrorBody` | `aicontentdrop_com/errors/get_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.get_reference

- **Route**: `GET /v1/engine/references/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_reference(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ReferenceRead`
- **Returns (raw)**: `ApiResult[ReferenceRead, GetReferenceErrorBody]`
- **Error**: `GetReferenceErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReferenceRead` | `aicontentdrop_com/models/reference_read.py` |
| `GetReferenceErrorBody` | `aicontentdrop_com/errors/get_reference_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.interject_drop

- **Route**: `POST /v1/engine/runs/{id}/interject`
- **Auth**: `api_key_auth`
- **Signature**: `def interject_drop(id_: UUID, body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, InterjectDropErrorBody]`
- **Error**: `InterjectDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 403, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsInterjectRequest` | `aicontentdrop_com/models/v1_engine_runs_interject_request.py` |
| `V1EngineRunsInterjectRequestDict` | `aicontentdrop_com/models/v1_engine_runs_interject_request.py` |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `InterjectDropErrorBody` | `aicontentdrop_com/errors/interject_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.list_drops

- **Route**: `GET /v1/engine/runs`
- **Auth**: `api_key_auth`
- **Signature**: `def list_drops(*, limit: int | None = None, before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `before` — query
- **Returns (parsed)**: `DropList`
- **Returns (raw)**: `ApiResult[DropList, ListDropsErrorBody]`
- **Error**: `ListDropsErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropList` | `aicontentdrop_com/models/drop_list.py` |
| `ListDropsErrorBody` | `aicontentdrop_com/errors/list_drops_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.list_lanes

- **Route**: `GET /v1/engine/lanes`
- **Auth**: `api_key_auth`
- **Signature**: `def list_lanes(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DropLanes`
- **Returns (raw)**: `ApiResult[DropLanes, ListLanesErrorBody]`
- **Error**: `ListLanesErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropLanes` | `aicontentdrop_com/models/drop_lanes.py` |
| `ListLanesErrorBody` | `aicontentdrop_com/errors/list_lanes_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.propose_drop

- **Route**: `POST /v1/engine/runs/propose`
- **Auth**: `api_key_auth`
- **Signature**: `def propose_drop(body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DropProposal`
- **Returns (raw)**: `ApiResult[DropProposal, ProposeDropErrorBody]`
- **Error**: `ProposeDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 422, 500, 503] · `Error` [401] · `DropNotFound` [404] · `V1EngineRunsProposeResponse` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsProposeRequest` | `aicontentdrop_com/models/v1_engine_runs_propose_request.py` |
| `V1EngineRunsProposeRequestDict` | `aicontentdrop_com/models/v1_engine_runs_propose_request.py` |
| `DropProposal` | `aicontentdrop_com/models/drop_proposal.py` |
| `ProposeDropErrorBody` | `aicontentdrop_com/errors/propose_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |
| `V1EngineRunsProposeResponse` | `aicontentdrop_com/models/unions/v1_engine_runs_propose_response.py` |

### client.drops.set_reference_class

- **Route**: `POST /v1/engine/runs/{id}/reference-class`
- **Auth**: `api_key_auth`
- **Signature**: `def set_reference_class(id_: UUID, body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, SetReferenceClassErrorBody]`
- **Error**: `SetReferenceClassErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 409, 500] · `Error` [401, 429] · `ReferenceErrorModel` [403] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsReferenceClassRequest` | `aicontentdrop_com/models/v1_engine_runs_reference_class_request.py` |
| `V1EngineRunsReferenceClassRequestDict` | `aicontentdrop_com/models/v1_engine_runs_reference_class_request.py` |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `SetReferenceClassErrorBody` | `aicontentdrop_com/errors/set_reference_class_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `ReferenceErrorModel` | `aicontentdrop_com/models/reference_error_model.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.share_drop

- **Route**: `POST /v1/engine/runs/{id}/share`
- **Auth**: `api_key_auth`
- **Signature**: `def share_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DropShare`
- **Returns (raw)**: `ApiResult[DropShare, ShareDropErrorBody]`
- **Error**: `ShareDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropShare` | `aicontentdrop_com/models/drop_share.py` |
| `ShareDropErrorBody` | `aicontentdrop_com/errors/share_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.start_drop

- **Route**: `POST /v1/engine/runs`
- **Auth**: `api_key_auth`
- **Signature**: `def start_drop(body: V1EngineRunsRequest | V1EngineRunsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, StartDropErrorBody]`
- **Error**: `StartDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 402, 403, 500] · `Error` [401] · `DropNotFound` [404] · `V1EngineRunsResponse` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsRequest` | `aicontentdrop_com/models/v1_engine_runs_request.py` |
| `V1EngineRunsRequestDict` | `aicontentdrop_com/models/v1_engine_runs_request.py` |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `StartDropErrorBody` | `aicontentdrop_com/errors/start_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |
| `V1EngineRunsResponse` | `aicontentdrop_com/models/unions/v1_engine_runs_response.py` |

### client.drops.stop_drop

- **Route**: `POST /v1/engine/runs/{id}/stop`
- **Auth**: `api_key_auth`
- **Signature**: `def stop_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, StopDropErrorBody]`
- **Error**: `StopDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500, 503] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `StopDropErrorBody` | `aicontentdrop_com/errors/stop_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.unshare_drop

- **Route**: `DELETE /v1/engine/runs/{id}/share`
- **Auth**: `api_key_auth`
- **Signature**: `def unshare_drop(id_: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DropDeleted`
- **Returns (raw)**: `ApiResult[DropDeleted, UnshareDropErrorBody]`
- **Error**: `UnshareDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DropDeleted` | `aicontentdrop_com/models/drop_deleted.py` |
| `UnshareDropErrorBody` | `aicontentdrop_com/errors/unshare_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

### client.drops.update_drop

- **Route**: `PATCH /v1/engine/runs/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def update_drop(id_: UUID, body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `DropRunEnvelope`
- **Returns (raw)**: `ApiResult[DropRunEnvelope, UpdateDropErrorBody]`
- **Error**: `UpdateDropErrorBody` — **Case A (typed)**
- **Error arms**: `DropError` [400, 403, 409, 500] · `Error` [401, 429] · `DropNotFound` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1EngineRunsRequestUpdateDrop` | `aicontentdrop_com/models/v1_engine_runs_request_update_drop.py` |
| `V1EngineRunsRequestUpdateDropDict` | `aicontentdrop_com/models/v1_engine_runs_request_update_drop.py` |
| `DropRunEnvelope` | `aicontentdrop_com/models/drop_run_envelope.py` |
| `UpdateDropErrorBody` | `aicontentdrop_com/errors/update_drop_error.py` |
| `DropError` | `aicontentdrop_com/models/drop_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |
| `DropNotFound` | `aicontentdrop_com/models/unions/drop_not_found.py` |

