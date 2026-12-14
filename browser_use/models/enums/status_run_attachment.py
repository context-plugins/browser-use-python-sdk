from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRunAttachment(str, Enum):
    """"pending" | "uploaded"."""

    PENDING = "pending"
    UPLOADED = "uploaded"

    __str__ = str.__str__


StatusRunAttachmentOrStr: TypeAlias = Annotated[StatusRunAttachment | str, open_enum_validator(StatusRunAttachment)]
