from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntegrationsStatusResponse(SdkBaseModel):
    provider: str
    is_connected: bool


class IntegrationsStatusResponseDict(TypedDict):
    provider: str
    is_connected: bool
