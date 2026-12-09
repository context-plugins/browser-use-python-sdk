from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_info import SessionInfo, SessionInfoDict


class SessionsResponse(SdkBaseModel):
    sessions: list[SessionInfo]
    next_cursor: Optional[str] = Field(default=UNSET, alias="nextCursor")
    has_more: bool = Field(default=False, alias="hasMore")


class SessionsResponseDict(TypedDict):
    sessions: list[SessionInfoDict]
    next_cursor: NotRequired[str]
    has_more: NotRequired[bool]
