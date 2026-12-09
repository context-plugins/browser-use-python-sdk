from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status import StatusOrStr


class RunsStatusResponse(SdkBaseModel):
    status: StatusOrStr


class RunsStatusResponseDict(TypedDict):
    status: StatusOrStr
