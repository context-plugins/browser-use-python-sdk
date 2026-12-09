from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.detail_api_key_spend_limit_error import DetailApiKeySpendLimitError, DetailApiKeySpendLimitErrorDict


class ApiKeySpendLimitError(SdkBaseModel):
    """FastAPI wraps endpoint errors in a top-level ``detail`` field."""

    detail: DetailApiKeySpendLimitError


class ApiKeySpendLimitErrorDict(TypedDict):
    detail: DetailApiKeySpendLimitErrorDict
