from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Browsers404ErrorModel(SdkBaseModel):
    detail: str = "Profile not found"


class Browsers404ErrorModelDict(TypedDict):
    detail: NotRequired[str]
