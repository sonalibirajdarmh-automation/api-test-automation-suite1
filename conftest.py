import pytest

from utilities.api_client import ApiClient


@pytest.fixture
def api_client():
    client=ApiClient()
    return client
