import pytest

from openapi_test_client.clients.demo_app import DemoAppAPIClient
from openapi_test_client.libraries.types import ResponseModelError
from tests.integration.helper import TypedUser, TypedUsersAPI

pytestmark = [pytest.mark.integrationtest, pytest.mark.xdist_group("integration/api")]


class TestTypedResponse:
    """Tests for API functions annotated with `RestResponse[T]`"""

    @pytest.fixture
    def typed_users_api(self, api_client: DemoAppAPIClient) -> TypedUsersAPI:
        """Typed user APIs on a logged-in client"""
        return TypedUsersAPI(api_client)

    @pytest.mark.parametrize("validation_mode", [False, True])
    def test_response_data_is_converted_to_declared_type(
        self, typed_users_api: TypedUsersAPI, validation_mode: bool
    ) -> None:
        """Test that response data is converted to the declared model, with or without request validation"""
        user_id = 5
        r = typed_users_api.get_user(user_id, validate=validation_mode)
        assert r.status_code == 200, "The API call failed"
        assert r.response == TypedUser.seeded(user_id), "The data was not converted to the declared model"

    def test_list_response_data_is_converted_to_declared_type(self, typed_users_api: TypedUsersAPI) -> None:
        """Test that each item of list response data is converted to the declared model"""
        r = typed_users_api.get_users()
        assert r.status_code == 200, "The API call failed"
        item_types = {type(x) for x in r.response}
        assert item_types == {TypedUser}, "The list is empty, or not every item was converted to the declared model"

    def test_error_response_data_is_not_converted(self, typed_users_api: TypedUsersAPI) -> None:
        """Test that data of a non-2xx response is left as it is"""
        r = typed_users_api.get_user(999999)
        assert r.status_code == 404, "The user was expected to be missing"
        assert r.response["error"]["code"] == r.status_code, "The error data was not left as it is"

    def test_reading_response_data_raises_when_it_does_not_match_declared_type(
        self, typed_users_api: TypedUsersAPI
    ) -> None:
        """Test that a data mismatch is reported when the data is read, not by the API call"""
        r = typed_users_api.get_mismatched_user(5)
        assert r.status_code == 200, "The API call itself should succeed"
        with pytest.raises(ResponseModelError, match=r"response\.nonexistent_field: Field required"):
            _ = r.response
