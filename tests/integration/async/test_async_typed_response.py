import pytest

from openapi_test_client.clients.demo_app import DemoAppAPIClient
from tests.integration.helper import TypedUser, TypedUsersAPI

pytestmark = [pytest.mark.integrationtest, pytest.mark.xdist_group("integration/api")]


class TestAsyncTypedResponse:
    """Tests for API functions annotated with `RestResponse[T]` on an async client"""

    async def test_response_data_is_converted_to_declared_type(self, async_api_client: DemoAppAPIClient) -> None:
        """Test that response data is converted to the declared model in async mode"""
        r = await async_api_client.auth.login(username="foo", password="bar")
        assert r.ok, "Login failed"

        user_id = 5
        r = await TypedUsersAPI(async_api_client).get_user(user_id)
        assert r.status_code == 200, "The API call failed"
        assert r.response == TypedUser.seeded(user_id), "The data was not converted to the declared model"
