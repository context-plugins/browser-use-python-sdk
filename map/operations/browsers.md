<!-- Generated file — do not edit; regenerated with the SDK. -->

# Browsers — operations

Accessor: `client.browsers` · Source: `browser_use/apis/browsers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.browsers.create_browser_session_browsers_post

- **Route**: `POST /browsers`
- **Auth**: `api_key_header`
- **Signature**: `def create_browser_session_browsers_post(body: CreateBrowserSessionRequest | CreateBrowserSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BrowsersResponseCreateBrowserSessionBrowsersPost`
- **Returns (raw)**: `ApiResult[BrowsersResponseCreateBrowserSessionBrowsersPost, CreateBrowserSessionBrowsersPostErrorBody]`
- **Error**: `CreateBrowserSessionBrowsersPostErrorBody` — **Case A (typed)**
- **Error arms**: `Browsers402ErrorCreateBrowserSessionBrowsersPost` [402] · `Browsers403ErrorCreateBrowserSessionBrowsersPost` [403] · `Browsers404ErrorModel` [404] · `ValidationError` [422] · `Browsers429ErrorCreateBrowserSessionBrowsersPost` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateBrowserSessionRequest` | `browser_use/models/create_browser_session_request.py` |
| `CreateBrowserSessionRequestDict` | `browser_use/models/create_browser_session_request.py` |
| `BrowsersResponseCreateBrowserSessionBrowsersPost` | `browser_use/models/browsers_response_create_browser_session_browsers_post.py` |
| `CreateBrowserSessionBrowsersPostErrorBody` | `browser_use/errors/create_browser_session_browsers_post_error.py` |
| `Browsers402ErrorCreateBrowserSessionBrowsersPost` | `browser_use/models/browsers402_error_create_browser_session_browsers_post.py` |
| `Browsers403ErrorCreateBrowserSessionBrowsersPost` | `browser_use/models/browsers403_error_create_browser_session_browsers_post.py` |
| `Browsers404ErrorModel` | `browser_use/models/browsers404_error_model.py` |
| `ValidationError` | `browser_use/models/validation_error.py` |
| `Browsers429ErrorCreateBrowserSessionBrowsersPost` | `browser_use/models/browsers429_error_create_browser_session_browsers_post.py` |

### client.browsers.get_browser_session_browsers_session_id_get

- **Route**: `GET /browsers/{session_id}`
- **Auth**: `api_key_header`
- **Signature**: `def get_browser_session_browsers_session_id_get(session_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_id`
- **Params**: `session_id` — path
- **Returns (parsed)**: `BrowsersResponseWithId`
- **Returns (raw)**: `ApiResult[BrowsersResponseWithId, GetBrowserSessionBrowsersSessionIdGetErrorBody]`
- **Error**: `GetBrowserSessionBrowsersSessionIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `Browsers404ErrorModel` [404] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersResponseWithId` | `browser_use/models/browsers_response_with_id.py` |
| `GetBrowserSessionBrowsersSessionIdGetErrorBody` | `browser_use/errors/get_browser_session_browsers_session_id_get_error.py` |
| `Browsers404ErrorModel` | `browser_use/models/browsers404_error_model.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.browsers.list_browser_session_downloads_browsers_session_id_downloads_get

- **Route**: `GET /browsers/{session_id}/downloads`
- **Auth**: `api_key_header`
- **Signature**: `def list_browser_session_downloads_browsers_session_id_downloads_get(session_id: UUID, *, limit: int | None = 50, cursor: str | None = None, include_urls: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_id`
- **Params**: `session_id` — path · `limit` — query · `cursor` — query · `include_urls` — query `includeUrls`
- **Returns (parsed)**: `BrowsersDownloadsResponse`
- **Returns (raw)**: `ApiResult[BrowsersDownloadsResponse, ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody]`
- **Error**: `ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody` — **Case A (typed)**
- **Error arms**: `BrowsersDownloads404ErrorListBrowserSessionDownloadsBrowsersSessionIdDownloadsGet` [404] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersDownloadsResponse` | `browser_use/models/browsers_downloads_response.py` |
| `ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody` | `browser_use/errors/list_browser_session_downloads_browsers_session_id_downloads_get_error.py` |
| `BrowsersDownloads404ErrorListBrowserSessionDownloadsBrowsersSessionIdDownloadsGet` | `browser_use/models/browsers_downloads404_error_list_browser_session_downloads_browsers_session_id_downloads_get.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.browsers.list_browser_sessions_browsers_get

- **Route**: `GET /browsers`
- **Auth**: `api_key_header`
- **Signature**: `def list_browser_sessions_browsers_get(*, metadata: list[str] | None = None, page_size: int | None = 10, page_number: int | None = 1, filter_by: BrowserSessionStatusOrStr | None = None, agent_session_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `metadata` — query · `page_size` — query `pageSize` · `page_number` — query `pageNumber` · `filter_by` — query `filterBy` · `agent_session_id` — query `agentSessionId`
- **Returns (parsed)**: `BrowsersResponse`
- **Returns (raw)**: `ApiResult[BrowsersResponse, ListBrowserSessionsBrowsersGetErrorBody]`
- **Error**: `ListBrowserSessionsBrowsersGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowserSessionStatusOrStr` | `browser_use/models/enums/browser_session_status.py` |
| `BrowsersResponse` | `browser_use/models/browsers_response.py` |
| `ListBrowserSessionsBrowsersGetErrorBody` | `browser_use/errors/list_browser_sessions_browsers_get_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.browsers.update_browser_session_browsers_session_id_patch

- **Route**: `PATCH /browsers/{session_id}`
- **Auth**: `api_key_header`
- **Signature**: `def update_browser_session_browsers_session_id_patch(session_id: UUID, body: UpdateBrowserSessionRequest | UpdateBrowserSessionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_id`, `body`
- **Params**: `session_id` — path · `body` — JSON body
- **Returns (parsed)**: `BrowsersResponseWithId`
- **Returns (raw)**: `ApiResult[BrowsersResponseWithId, UpdateBrowserSessionBrowsersSessionIdPatchErrorBody]`
- **Error**: `UpdateBrowserSessionBrowsersSessionIdPatchErrorBody` — **Case A (typed)**
- **Error arms**: `Browsers404ErrorModel` [404] · `ValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateBrowserSessionRequest` | `browser_use/models/update_browser_session_request.py` |
| `UpdateBrowserSessionRequestDict` | `browser_use/models/update_browser_session_request.py` |
| `BrowsersResponseWithId` | `browser_use/models/browsers_response_with_id.py` |
| `UpdateBrowserSessionBrowsersSessionIdPatchErrorBody` | `browser_use/errors/update_browser_session_browsers_session_id_patch_error.py` |
| `Browsers404ErrorModel` | `browser_use/models/browsers404_error_model.py` |
| `ValidationError` | `browser_use/models/validation_error.py` |

