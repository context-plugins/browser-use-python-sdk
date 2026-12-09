from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.loc import Loc, LocDict


class ValidationErrorError(SdkBaseModel):
    loc: list[Loc]
    msg: str
    type_: str = Field(alias="type")


class ValidationErrorErrorDict(TypedDict):
    loc: list[LocDict]
    msg: str
    type_: str
