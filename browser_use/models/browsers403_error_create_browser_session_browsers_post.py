from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Browsers403ErrorCreateBrowserSessionBrowsersPost(SdkBaseModel):
    detail: str = "Maximum session timeout is 4 hours (240 minutes)."


class Browsers403ErrorCreateBrowserSessionBrowsersPostDict(TypedDict):
    detail: NotRequired[str]
