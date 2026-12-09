from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IntegrationsCategoriesResponse(SdkBaseModel):
    categories: list[str]


class IntegrationsCategoriesResponseDict(TypedDict):
    categories: list[str]
