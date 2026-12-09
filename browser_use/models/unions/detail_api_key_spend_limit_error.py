from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_key_spend_limit_detail import ApiKeySpendLimitDetail, ApiKeySpendLimitDetailDict

DetailApiKeySpendLimitError: TypeAlias = Annotated[
    str | ApiKeySpendLimitDetail | Unknown, Field(union_mode="left_to_right")
]

DetailApiKeySpendLimitErrorDict: TypeAlias = str | ApiKeySpendLimitDetailDict
