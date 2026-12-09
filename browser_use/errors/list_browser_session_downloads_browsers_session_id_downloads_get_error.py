from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.browsers_downloads404_error_list_browser_session_downloads_browsers_session_id_downloads_get import (
    BrowsersDownloads404ErrorListBrowserSessionDownloadsBrowsersSessionIdDownloadsGet,
)
from ..models.http_validation_error import HttpValidationError

ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody: TypeAlias = (
    BrowsersDownloads404ErrorListBrowserSessionDownloadsBrowsersSessionIdDownloadsGet | HttpValidationError | RawError
)


@dataclass(frozen=True, slots=True)
class _ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetError:
    def map(
        self, status_code: int, content: bytes
    ) -> ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody:
        match status_code:
            case 404:
                return decode_json[BrowsersDownloads404ErrorListBrowserSessionDownloadsBrowsersSessionIdDownloadsGet](
                    content
                )
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


list_browser_session_downloads_browsers_session_id_downloads_get_error_mapper: Final[
    ErrorMapper[ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetErrorBody]
] = _ListBrowserSessionDownloadsBrowsersSessionIdDownloadsGetError()
