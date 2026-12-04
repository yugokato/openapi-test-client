from typing import ParamSpec

from api_client_core.core.endpoints.endpoint_handler import EndpointHandler as _EndpointHandler
from api_client_core.core.types import ResponseModelT

__all__ = ["EndpointHandler"]

P = ParamSpec("P")


class EndpointHandler(_EndpointHandler[P, ResponseModelT]):
    """Thin typing overlay around the core `EndpointHandler`.

    See the `endpoint_handler.pyi` stub for the narrowed `__get__` return type. See the core `EndpointHandler` class
    for behavior.
    """
