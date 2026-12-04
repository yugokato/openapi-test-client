from typing import Any, ParamSpec

from api_client_core.core.endpoints.endpoint_handler import EndpointHandler as _EndpointHandler
from api_client_core.core.types import ResponseModelT
from api_client_core.types import RestResponse

from openapi_test_client.libraries.base import BaseOpenAPI
from openapi_test_client.libraries.endpoints.endpoint_func import AsyncEndpointFunc, SyncEndpointFunc

__all__ = ["EndpointHandler"]

P = ParamSpec("P")

class EndpointHandler(_EndpointHandler[P, ResponseModelT]):
    """Narrowed-type stub for `EndpointHandler`.

    See the api-client-core `EndpointHandler` class for behavior.
    """

    def __get__(
        self, instance: BaseOpenAPI[Any] | None, owner: type[BaseOpenAPI[Any]]
    ) -> SyncEndpointFunc[P, RestResponse[ResponseModelT]] | AsyncEndpointFunc[P, RestResponse[ResponseModelT]]: ...
