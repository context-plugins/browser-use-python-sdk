from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class BrowsersDownloads404Error(SdkBaseModel):
    detail: str = "Session not found"


class BrowsersDownloads404ErrorDict(TypedDict):
    detail: NotRequired[str]
