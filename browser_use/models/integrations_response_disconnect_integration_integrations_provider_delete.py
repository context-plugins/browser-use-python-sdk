from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntegrationsResponseDisconnectIntegrationIntegrationsProviderDelete(SdkBaseModel):
    success: bool
    provider: str


class IntegrationsResponseDisconnectIntegrationIntegrationsProviderDeleteDict(TypedDict):
    success: bool
    provider: str
