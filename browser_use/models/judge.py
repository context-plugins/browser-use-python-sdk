from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Judge(SdkBaseModel):
    context: Optional[str] = UNSET


class JudgeDict(TypedDict):
    context: NotRequired[str]
