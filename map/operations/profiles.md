<!-- Generated file — do not edit; regenerated with the SDK. -->

# Profiles — operations

Accessor: `client.profiles` · Source: `browser_use/apis/profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profiles.create_profile_profiles_post

- **Route**: `POST /profiles`
- **Auth**: `api_key_header`
- **Signature**: `def create_profile_profiles_post(*, body: ProfileCreateRequest | ProfileCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ProfilesResponseWithId`
- **Returns (raw)**: `ApiResult[ProfilesResponseWithId, CreateProfileProfilesPostErrorBody]`
- **Error**: `CreateProfileProfilesPostErrorBody` — **Case A (typed)**
- **Error arms**: `Profiles402ErrorCreateProfileProfilesPost` [402] · `ValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileCreateRequest` | `browser_use/models/profile_create_request.py` |
| `ProfileCreateRequestDict` | `browser_use/models/profile_create_request.py` |
| `ProfilesResponseWithId` | `browser_use/models/profiles_response_with_id.py` |
| `CreateProfileProfilesPostErrorBody` | `browser_use/errors/create_profile_profiles_post_error.py` |
| `Profiles402ErrorCreateProfileProfilesPost` | `browser_use/models/profiles402_error_create_profile_profiles_post.py` |
| `ValidationError` | `browser_use/models/validation_error.py` |

### client.profiles.delete_browser_profile_profiles_profile_id_delete

- **Route**: `DELETE /profiles/{profile_id}`
- **Auth**: `api_key_header`
- **Signature**: `def delete_browser_profile_profiles_profile_id_delete(profile_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBrowserProfileProfilesProfileIdDeleteErrorBody]`
- **Error**: `DeleteBrowserProfileProfilesProfileIdDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBrowserProfileProfilesProfileIdDeleteErrorBody` | `browser_use/errors/delete_browser_profile_profiles_profile_id_delete_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.profiles.get_profile_profiles_profile_id_get

- **Route**: `GET /profiles/{profile_id}`
- **Auth**: `api_key_header`
- **Signature**: `def get_profile_profiles_profile_id_get(profile_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path
- **Returns (parsed)**: `ProfilesResponseWithId`
- **Returns (raw)**: `ApiResult[ProfilesResponseWithId, GetProfileProfilesProfileIdGetErrorBody]`
- **Error**: `GetProfileProfilesProfileIdGetErrorBody` — **Case A (typed)**
- **Error arms**: `Profiles404ErrorModel` [404] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilesResponseWithId` | `browser_use/models/profiles_response_with_id.py` |
| `GetProfileProfilesProfileIdGetErrorBody` | `browser_use/errors/get_profile_profiles_profile_id_get_error.py` |
| `Profiles404ErrorModel` | `browser_use/models/profiles404_error_model.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.profiles.list_profiles_profiles_get

- **Route**: `GET /profiles`
- **Auth**: `api_key_header`
- **Signature**: `def list_profiles_profiles_get(*, page_size: int | None = 10, page_number: int | None = 1, query: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `page_number` — query `pageNumber` · `query` — query
- **Returns (parsed)**: `ProfilesResponse`
- **Returns (raw)**: `ApiResult[ProfilesResponse, ListProfilesProfilesGetErrorBody]`
- **Error**: `ListProfilesProfilesGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilesResponse` | `browser_use/models/profiles_response.py` |
| `ListProfilesProfilesGetErrorBody` | `browser_use/errors/list_profiles_profiles_get_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.profiles.update_profile_profiles_profile_id_patch

- **Route**: `PATCH /profiles/{profile_id}`
- **Auth**: `api_key_header`
- **Signature**: `def update_profile_profiles_profile_id_patch(profile_id: UUID, body: ProfileUpdateRequest | ProfileUpdateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `body`
- **Params**: `profile_id` — path · `body` — JSON body
- **Returns (parsed)**: `ProfilesResponseWithId`
- **Returns (raw)**: `ApiResult[ProfilesResponseWithId, UpdateProfileProfilesProfileIdPatchErrorBody]`
- **Error**: `UpdateProfileProfilesProfileIdPatchErrorBody` — **Case A (typed)**
- **Error arms**: `Profiles404ErrorModel` [404] · `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfileUpdateRequest` | `browser_use/models/profile_update_request.py` |
| `ProfileUpdateRequestDict` | `browser_use/models/profile_update_request.py` |
| `ProfilesResponseWithId` | `browser_use/models/profiles_response_with_id.py` |
| `UpdateProfileProfilesProfileIdPatchErrorBody` | `browser_use/errors/update_profile_profiles_profile_id_patch_error.py` |
| `Profiles404ErrorModel` | `browser_use/models/profiles404_error_model.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

