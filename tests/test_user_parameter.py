import pytest
import requests
from config.config import BASE_URL
@pytest.mark.parametrize("user_id,expected_name",
    [
        (1,"Leanne Graham"),
        (2,"Ervin Howell"),
        (3,"Clementine Bauch")
    ])
def test_user_parameter(api_client,user_id,expected_name):
    url = BASE_URL + "/users/" + str(user_id)
    response = api_client.get(url)
    assert response.status_code == 200
    data = response.json()

    assert data['name'] == expected_name
    assert data['id'] == user_id
    print(data['name'])
    print(data['id'])

