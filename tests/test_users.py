from config.config import BASE_URL
def  test_get_user(api_client):
    url=f"{BASE_URL}/users/3"
    response = api_client.get(url)
    assert response.status_code == 200
    assert response.json()['name'] == "Clementine Bauch"
    assert response.json()['email'] == "Nathan@yesenia.net"

def test_create_users(api_client):
    url=f"{BASE_URL}/users"
    payload={"name":"Sonali","username":"QA_Tester","email":"sonali@test.com"}
    response = api_client.post(url, payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Sonali"
    assert response.json()["username"] == "QA_Tester"
    assert response.json()["email"] == "sonali@test.com"

def test_put_user(api_client):
    url=f"{BASE_URL}/users/3"
    payload={"name":"Sonali Updated","username":"QA_Tester","email":"updated@test.com"}
    response = api_client.put(url, payload)
    assert response.status_code == 200
    assert response.json()["name"] == "Sonali Updated"
    assert response.json()["username"] == "QA_Tester"
    assert response.json()["email"] == "updated@test.com"

def test_delete_user(api_client):
    url=f"{BASE_URL}/users/3"
    response = api_client.delete(url)
    assert response.status_code == 200






