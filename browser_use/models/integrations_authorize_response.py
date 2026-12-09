from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntegrationsAuthorizeResponse(SdkBaseModel):
    redirect_url: str
    provider: str


class IntegrationsAuthorizeResponseDict(TypedDict):
    redirect_url: str
    provider: str
