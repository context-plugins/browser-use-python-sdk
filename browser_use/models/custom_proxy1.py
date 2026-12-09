from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomProxy1(SdkBaseModel):
    """Custom proxy settings to use for the session. If not provided, our proxies will be used., Custom proxy for the
    browser. Overrides proxyCountryCode. Never stored or inherited by follow-up runs; pass it on each run that should
    use it."""

    host: Optional[str] = UNSET
    """Host of the proxy."""

    port: Optional[int] = UNSET
    """Port of the proxy."""

    username: Optional[str] = UNSET
    """Username for proxy authentication."""

    password: Optional[str] = UNSET
    """Password for proxy authentication."""

    ignore_cert_errors: bool = Field(default=False, alias="ignoreCertErrors")
    """Ignore TLS certificate errors. Enable this if your proxy uses a self-signed or untrusted certificate (e.g. Burp
    Suite, corporate proxies)."""


class CustomProxy1Dict(TypedDict):
    host: NotRequired[str]
    port: NotRequired[int]
    username: NotRequired[str]
    password: NotRequired[str]
    ignore_cert_errors: NotRequired[bool]
