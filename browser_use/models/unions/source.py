from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..inline_secret_source import InlineSecretSource, InlineSecretSourceDict
from ..one_password_secret_source import OnePasswordSecretSource, OnePasswordSecretSourceDict

Source: TypeAlias = Annotated[OnePasswordSecretSource | InlineSecretSource | Unknown, Field(union_mode="left_to_right")]

SourceDict: TypeAlias = OnePasswordSecretSourceDict | InlineSecretSourceDict
