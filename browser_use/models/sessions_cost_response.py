from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SessionsCostResponse(SdkBaseModel):
    session_id: UUID = Field(alias="sessionId")
    num_runs: int = Field(alias="numRuns")
    llm_cost_usd: str = Field(alias="llmCostUsd")
    search_cost_usd: str = Field(alias="searchCostUsd")
    browser_cost_usd: str = Field(alias="browserCostUsd")
    proxy_cost_usd: str = Field(alias="proxyCostUsd")
    proxy_used_mb: str = Field(alias="proxyUsedMb")
    total_cost_usd: str = Field(alias="totalCostUsd")


class SessionsCostResponseDict(TypedDict):
    session_id: UUID
    num_runs: int
    llm_cost_usd: str
    search_cost_usd: str
    browser_cost_usd: str
    proxy_cost_usd: str
    proxy_used_mb: str
    total_cost_usd: str
