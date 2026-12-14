from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BrowserSessionStatusVariantZmmawc(str, Enum):
    """Current status of the session (active/stopped)"""

    ACTIVE = "active"
    STOPPED = "stopped"

    __str__ = str.__str__


BrowserSessionStatusVariantZmmawcOrStr: TypeAlias = Annotated[
    BrowserSessionStatusVariantZmmawc | str, open_enum_validator(BrowserSessionStatusVariantZmmawc)
]
