from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ResponseGetSessionShareSessionsSessionIdShareGet(SdkBaseModel):
    id: Optional[UUID] = UNSET
    share_token: Optional[str] = Field(default=UNSET, alias="shareToken")
    session_id: Optional[UUID] = Field(default=UNSET, alias="sessionId")
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    view_count: Optional[int] = Field(default=UNSET, alias="viewCount")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    share_url: Optional[str] = Field(default=UNSET, alias="shareUrl")


class ResponseGetSessionShareSessionsSessionIdShareGetDict(TypedDict):
    id: NotRequired[UUID]
    share_token: NotRequired[str]
    session_id: NotRequired[UUID]
    is_active: NotRequired[bool]
    view_count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    share_url: NotRequired[str]
