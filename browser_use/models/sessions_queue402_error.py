from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.detail_api_key_spend_limit_error import DetailApiKeySpendLimitError, DetailApiKeySpendLimitErrorDict


class SessionsQueue402Error(SdkBaseModel):
    detail: DetailApiKeySpendLimitError


class SessionsQueue402ErrorDict(TypedDict):
    detail: DetailApiKeySpendLimitErrorDict
