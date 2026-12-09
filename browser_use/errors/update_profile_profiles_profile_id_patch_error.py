from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_validation_error import HttpValidationError
from ..models.profiles404_error_model import Profiles404ErrorModel

UpdateProfileProfilesProfileIdPatchErrorBody: TypeAlias = Profiles404ErrorModel | HttpValidationError | RawError


@dataclass(frozen=True, slots=True)
class _UpdateProfileProfilesProfileIdPatchError:
    def map(self, status_code: int, content: bytes) -> UpdateProfileProfilesProfileIdPatchErrorBody:
        match status_code:
            case 404:
                return decode_json[Profiles404ErrorModel](content)
            case 422:
                return decode_json[HttpValidationError](content)
            case _:
                return RawError(status_code, content)


update_profile_profiles_profile_id_patch_error_mapper: Final[
    ErrorMapper[UpdateProfileProfilesProfileIdPatchErrorBody]
] = _UpdateProfileProfilesProfileIdPatchError()
