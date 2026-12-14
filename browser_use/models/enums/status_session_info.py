from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSessionInfo(str, Enum):
    QUEUED = "queued"
    DISPATCHING = "dispatching"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusSessionInfoOrStr: TypeAlias = Annotated[StatusSessionInfo | str, open_enum_validator(StatusSessionInfo)]
