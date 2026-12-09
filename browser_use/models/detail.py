from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Detail(SdkBaseModel):
    code: str = "api_key_monthly_spend_limit_reached"
    message: Optional[str] = UNSET
    cap: Optional[float] = UNSET
    spent: Optional[float] = UNSET


class DetailDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
    cap: NotRequired[float]
    spent: NotRequired[float]
