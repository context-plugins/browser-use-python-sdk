from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode1 import Mode1OrStr


class StripeLinkResponse(SdkBaseModel):
    is_connected: bool = Field(alias="isConnected")
    connection_id: Optional[UUID] = Field(default=UNSET, alias="connectionId")
    link_email: Optional[str] = Field(default=UNSET, alias="linkEmail")
    mode: Optional[Mode1OrStr] = UNSET


class StripeLinkResponseDict(TypedDict):
    is_connected: bool
    connection_id: NotRequired[UUID]
    link_email: NotRequired[str]
    mode: NotRequired[Mode1OrStr]
