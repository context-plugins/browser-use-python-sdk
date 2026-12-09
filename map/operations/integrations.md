<!-- Generated file — do not edit; regenerated with the SDK. -->

# Integrations — operations

Accessor: `client.integrations` · Source: `browser_use/apis/integrations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.integrations.authorize_integration_integrations_provider_authorize_post

- **Route**: `POST /integrations/{provider}/authorize`
- **Auth**: `api_key_header`
- **Signature**: `def authorize_integration_integrations_provider_authorize_post(provider: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `provider`
- **Params**: `provider` — path
- **Returns (parsed)**: `IntegrationsAuthorizeResponse`
- **Returns (raw)**: `ApiResult[IntegrationsAuthorizeResponse, AuthorizeIntegrationIntegrationsProviderAuthorizePostErrorBody]`
- **Error**: `AuthorizeIntegrationIntegrationsProviderAuthorizePostErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsAuthorizeResponse` | `browser_use/models/integrations_authorize_response.py` |
| `AuthorizeIntegrationIntegrationsProviderAuthorizePostErrorBody` | `browser_use/errors/authorize_integration_integrations_provider_authorize_post_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.integrations.disconnect_integration_integrations_provider_delete

- **Route**: `DELETE /integrations/{provider}`
- **Auth**: `api_key_header`
- **Signature**: `def disconnect_integration_integrations_provider_delete(provider: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `provider`
- **Params**: `provider` — path
- **Returns (parsed)**: `IntegrationsResponseDisconnectIntegrationIntegrationsProviderDelete`
- **Returns (raw)**: `ApiResult[IntegrationsResponseDisconnectIntegrationIntegrationsProviderDelete, DisconnectIntegrationIntegrationsProviderDeleteErrorBody]`
- **Error**: `DisconnectIntegrationIntegrationsProviderDeleteErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsResponseDisconnectIntegrationIntegrationsProviderDelete` | `browser_use/models/integrations_response_disconnect_integration_integrations_provider_delete.py` |
| `DisconnectIntegrationIntegrationsProviderDeleteErrorBody` | `browser_use/errors/disconnect_integration_integrations_provider_delete_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.integrations.get_connection_status_integrations_provider_status_get

- **Route**: `GET /integrations/{provider}/status`
- **Auth**: `api_key_header`
- **Signature**: `def get_connection_status_integrations_provider_status_get(provider: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `provider`
- **Params**: `provider` — path
- **Returns (parsed)**: `IntegrationsStatusResponse`
- **Returns (raw)**: `ApiResult[IntegrationsStatusResponse, GetConnectionStatusIntegrationsProviderStatusGetErrorBody]`
- **Error**: `GetConnectionStatusIntegrationsProviderStatusGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsStatusResponse` | `browser_use/models/integrations_status_response.py` |
| `GetConnectionStatusIntegrationsProviderStatusGetErrorBody` | `browser_use/errors/get_connection_status_integrations_provider_status_get_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.integrations.list_categories_integrations_categories_get

- **Route**: `GET /integrations/categories`
- **Auth**: `api_key_header`
- **Signature**: `def list_categories_integrations_categories_get(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `IntegrationsCategoriesResponse`
- **Returns (raw)**: `ApiResult[IntegrationsCategoriesResponse, ListCategoriesIntegrationsCategoriesGetErrorBody]`
- **Error**: `ListCategoriesIntegrationsCategoriesGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsCategoriesResponse` | `browser_use/models/integrations_categories_response.py` |
| `ListCategoriesIntegrationsCategoriesGetErrorBody` | `browser_use/errors/list_categories_integrations_categories_get_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

### client.integrations.list_integrations_integrations_get

- **Route**: `GET /integrations`
- **Auth**: `api_key_header`
- **Signature**: `def list_integrations_integrations_get(*, limit: int | None = None, offset: int | None = 0, search: str | None = None, popular_only: bool | None = False, connected_only: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query · `search` — query · `popular_only` — query · `connected_only` — query
- **Returns (parsed)**: `IntegrationsResponse`
- **Returns (raw)**: `ApiResult[IntegrationsResponse, ListIntegrationsIntegrationsGetErrorBody]`
- **Error**: `ListIntegrationsIntegrationsGetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpValidationError` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntegrationsResponse` | `browser_use/models/integrations_response.py` |
| `ListIntegrationsIntegrationsGetErrorBody` | `browser_use/errors/list_integrations_integrations_get_error.py` |
| `HttpValidationError` | `browser_use/models/http_validation_error.py` |

