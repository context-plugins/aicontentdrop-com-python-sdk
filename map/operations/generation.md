<!-- Generated file — do not edit; regenerated with the SDK. -->

# Generation — operations

Accessor: `client.generation` · Source: `aicontentdrop_com/apis/generation.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.generation.generate_image

- **Route**: `POST /v1/generate/image`
- **Auth**: `api_key_auth`
- **Signature**: `def generate_image(body: V1GenerateImageRequest | V1GenerateImageRequestDict, *, sandbox: SandboxOrStr | None = None, x_sandbox: XSandboxOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `sandbox` — query · `x_sandbox` — header `X-Sandbox` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `GenerationAccepted`
- **Returns (raw)**: `ApiResult[GenerationAccepted, GenerateImageErrorBody]`
- **Error**: `GenerateImageErrorBody` — **Case A (typed)**
- **Error arms**: `GenerationError` [400, 402, 409] · `Error` [401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1GenerateImageRequest` | `aicontentdrop_com/models/v1_generate_image_request.py` |
| `V1GenerateImageRequestDict` | `aicontentdrop_com/models/v1_generate_image_request.py` |
| `SandboxOrStr` | `aicontentdrop_com/models/enums/sandbox.py` |
| `XSandboxOrStr` | `aicontentdrop_com/models/enums/x_sandbox.py` |
| `GenerationAccepted` | `aicontentdrop_com/models/generation_accepted.py` |
| `GenerateImageErrorBody` | `aicontentdrop_com/errors/generate_image_error.py` |
| `GenerationError` | `aicontentdrop_com/models/generation_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.generation.generate_video

- **Route**: `POST /v1/generate/video`
- **Auth**: `api_key_auth`
- **Signature**: `def generate_video(body: V1GenerateVideoRequest | V1GenerateVideoRequestDict, *, sandbox: SandboxOrStr | None = None, x_sandbox: XSandboxOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `sandbox` — query · `x_sandbox` — header `X-Sandbox` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `GenerationAccepted`
- **Returns (raw)**: `ApiResult[GenerationAccepted, GenerateVideoErrorBody]`
- **Error**: `GenerateVideoErrorBody` — **Case A (typed)**
- **Error arms**: `GenerationError` [400, 402, 409] · `Error` [401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1GenerateVideoRequest` | `aicontentdrop_com/models/v1_generate_video_request.py` |
| `V1GenerateVideoRequestDict` | `aicontentdrop_com/models/v1_generate_video_request.py` |
| `SandboxOrStr` | `aicontentdrop_com/models/enums/sandbox.py` |
| `XSandboxOrStr` | `aicontentdrop_com/models/enums/x_sandbox.py` |
| `GenerationAccepted` | `aicontentdrop_com/models/generation_accepted.py` |
| `GenerateVideoErrorBody` | `aicontentdrop_com/errors/generate_video_error.py` |
| `GenerationError` | `aicontentdrop_com/models/generation_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.generation.get_video

- **Route**: `GET /v1/videos/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_video(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Video`
- **Returns (raw)**: `ApiResult[Video, GetVideoErrorBody]`
- **Error**: `GetVideoErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Video` | `aicontentdrop_com/models/video.py` |
| `GetVideoErrorBody` | `aicontentdrop_com/errors/get_video_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

### client.generation.list_videos

- **Route**: `GET /v1/videos`
- **Auth**: `api_key_auth`
- **Signature**: `def list_videos(*, limit: int | None = 20, cursor: str | None = None, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `offset` — query
- **Returns (parsed)**: `V1VideosResponse`
- **Returns (raw)**: `ApiResult[V1VideosResponse, ListVideosErrorBody]`
- **Error**: `ListVideosErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1VideosResponse` | `aicontentdrop_com/models/v1_videos_response.py` |
| `ListVideosErrorBody` | `aicontentdrop_com/errors/list_videos_error.py` |
| `Error` | `aicontentdrop_com/models/error.py` |

