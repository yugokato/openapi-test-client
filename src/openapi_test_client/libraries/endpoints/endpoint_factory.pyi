from collections.abc import Callable, Coroutine
from typing import Any, Concatenate, ParamSpec, TypeAlias, TypeVar, overload

from api_client_core.core.endpoints.endpoint_factory import endpoint as _endpoint
from api_client_core.core.endpoints.endpoint_handler import PendingOperations
from api_client_core.core.types import ResponseModelT
from api_client_core.types import RestResponse

from openapi_test_client.libraries.base import BaseOpenAPI
from openapi_test_client.libraries.endpoints.endpoint_handler import EndpointHandler

__all__ = ["endpoint"]

T = TypeVar("T", bound=BaseOpenAPI[Any])
P = ParamSpec("P")

_OrigFunc: TypeAlias = Callable[
    Concatenate[T, P], RestResponse[ResponseModelT] | Coroutine[Any, Any, RestResponse[ResponseModelT]]
]
_HandlerOrPending: TypeAlias = EndpointHandler[P, ResponseModelT] | PendingOperations[P, ResponseModelT]
_OrigFuncOrPending: TypeAlias = _OrigFunc[T, P, ResponseModelT] | PendingOperations[P, ResponseModelT]

class endpoint(_endpoint):
    """Narrowed-type stub for `endpoint`.

    See the api-client-core `endpoint` class for behavior.
    """

    @staticmethod
    def get(
        path: str, **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def post(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def delete(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def put(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def patch(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def options(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def head(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @staticmethod
    def trace(
        path: str, use_query_string: bool = ..., **default_raw_options: Any
    ) -> Callable[[_OrigFunc[T, P, ResponseModelT]], EndpointHandler[P, ResponseModelT]]: ...
    @overload
    @staticmethod
    def undocumented(obj: type[T]) -> type[T]: ...
    @overload
    @staticmethod
    def undocumented(obj: EndpointHandler[P, ResponseModelT]) -> EndpointHandler[P, ResponseModelT]: ...
    @overload
    @staticmethod
    def undocumented(obj: _OrigFuncOrPending[T, P, ResponseModelT]) -> PendingOperations[P, ResponseModelT]: ...
    @overload
    @staticmethod
    def is_public(obj: EndpointHandler[P, ResponseModelT]) -> EndpointHandler[P, ResponseModelT]: ...
    @overload
    @staticmethod
    def is_public(obj: _OrigFuncOrPending[T, P, ResponseModelT]) -> PendingOperations[P, ResponseModelT]: ...
    @overload
    @staticmethod
    def is_deprecated(obj: type[T]) -> type[T]: ...
    @overload
    @staticmethod
    def is_deprecated(obj: EndpointHandler[P, ResponseModelT]) -> EndpointHandler[P, ResponseModelT]: ...
    @overload
    @staticmethod
    def is_deprecated(obj: _OrigFuncOrPending[T, P, ResponseModelT]) -> PendingOperations[P, ResponseModelT]: ...
    @staticmethod
    def content_type(
        content_type: str,
    ) -> Callable[[_HandlerOrPending[P, ResponseModelT]], _HandlerOrPending[P, ResponseModelT]]: ...
