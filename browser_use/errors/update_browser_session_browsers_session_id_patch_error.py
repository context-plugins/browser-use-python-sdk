from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.browsers404_error_model import Browsers404ErrorModel
from ..models.validation_error import ValidationError

UpdateBrowserSessionBrowsersSessionIdPatchErrorBody: TypeAlias = Browsers404ErrorModel | ValidationError | RawError


@dataclass(frozen=True, slots=True)
class _UpdateBrowserSessionBrowsersSessionIdPatchError:
    def map(self, status_code: int, content: bytes) -> UpdateBrowserSessionBrowsersSessionIdPatchErrorBody:
        match status_code:
            case 404:
                return decode_json[Browsers404ErrorModel](content)
            case 422:
                return decode_json[ValidationError](content)
            case _:
                return RawError(status_code, content)


update_browser_session_browsers_session_id_patch_error_mapper: Final[
    ErrorMapper[UpdateBrowserSessionBrowsersSessionIdPatchErrorBody]
] = _UpdateBrowserSessionBrowsersSessionIdPatchError()
