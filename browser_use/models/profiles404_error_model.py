from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Profiles404ErrorModel(SdkBaseModel):
    detail: str = "Too many concurrent active sessions. Please wait for one to finish, kill one, or upgrade your plan."


class Profiles404ErrorModelDict(TypedDict):
    detail: NotRequired[str]
