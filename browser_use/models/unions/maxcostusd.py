from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

Maxcostusd: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]

MaxcostusdDict: TypeAlias = str | float
