from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.browsers402_error_create_browser_session_browsers_post import (
    Browsers402ErrorCreateBrowserSessionBrowsersPost,
)
from ..models.browsers403_error_create_browser_session_browsers_post import (
    Browsers403ErrorCreateBrowserSessionBrowsersPost,
)
from ..models.browsers404_error_model import Browsers404ErrorModel
from ..models.browsers429_error_create_browser_session_browsers_post import (
    Browsers429ErrorCreateBrowserSessionBrowsersPost,
)
from ..models.validation_error import ValidationError

CreateBrowserSessionBrowsersPostErrorBody: TypeAlias = (
    Browsers402ErrorCreateBrowserSessionBrowsersPost
    | Browsers403ErrorCreateBrowserSessionBrowsersPost
    | Browsers404ErrorModel
    | ValidationError
    | Browsers429ErrorCreateBrowserSessionBrowsersPost
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateBrowserSessionBrowsersPostError:
    def map(self, status_code: int, content: bytes) -> CreateBrowserSessionBrowsersPostErrorBody:
        match status_code:
            case 402:
                return decode_json[Browsers402ErrorCreateBrowserSessionBrowsersPost](content)
            case 403:
                return decode_json[Browsers403ErrorCreateBrowserSessionBrowsersPost](content)
            case 404:
                return decode_json[Browsers404ErrorModel](content)
            case 422:
                return decode_json[ValidationError](content)
            case 429:
                return decode_json[Browsers429ErrorCreateBrowserSessionBrowsersPost](content)
            case _:
                return RawError(status_code, content)


create_browser_session_browsers_post_error_mapper: Final[
    ErrorMapper[CreateBrowserSessionBrowsersPostErrorBody]
] = _CreateBrowserSessionBrowsersPostError()
