import pytest
import requests
from config.config import BASE_URL
def test_get_invalid_user(api_client):
    url=f"{BASE_URL}/users/999"
    response = api_client.get(url)
    assert response.status_code == 404

def test_get_invalid_post(api_client):
    url=f"{BASE_URL}/posts/999"
    response = api_client.get(url)
    assert response.status_code == 404

def test_invalid_endpoint(api_client):
    url=f"{BASE_URL}/invalidendpoint"
    response = api_client.get(url)
    assert response.status_code == 404

@pytest.mark.parametrize("user_id",
    [
        (999),
        (1000),
        (2000)
    ])
def test_user_id(api_client,user_id):
    url = BASE_URL + "/users/" + str(user_id)
    response = api_client.get(url)
    assert response.status_code == 404
    data = response.json()

