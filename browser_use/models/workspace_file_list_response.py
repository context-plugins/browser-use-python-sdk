from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .browser_download_file import BrowserDownloadFile, BrowserDownloadFileDict


class WorkspaceFileListResponse(SdkBaseModel):
    files: list[BrowserDownloadFile]
    next_cursor: Optional[str] = Field(default=UNSET, alias="nextCursor")
    has_more: bool = Field(default=False, alias="hasMore")


class WorkspaceFileListResponseDict(TypedDict):
    files: list[BrowserDownloadFileDict]
    next_cursor: NotRequired[str]
    has_more: NotRequired[bool]
