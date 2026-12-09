from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.max_cost_usd import MaxCostUsd, MaxCostUsdDict


class SessionCostCapRequest(SdkBaseModel):
    """Set the maximum spend for the active run in a session."""

    max_cost_usd: MaxCostUsd = Field(alias="maxCostUsd")


class SessionCostCapRequestDict(TypedDict):
    max_cost_usd: MaxCostUsdDict
