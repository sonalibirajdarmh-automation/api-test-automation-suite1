import requests

from config.config import BASE_URL
def test_get_posts():
    url = f'{BASE_URL}/posts'
    response = requests.get(url)
    assert response.status_code == 200
    data=response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "userId" in data[0]
    assert "id" in data[0]
    assert "title" in data[0]
    assert "body" in data[0]

def test_post_posts(api_client):
    url = f'{BASE_URL}/posts'
    payload = {"userId":1,"title":"API Automation","body":"learning API Testing with pytest"}
    response = api_client.post(url,payload)
    assert response.status_code == 201
    assert response.json()["title"] == "API Automation"
    assert response.json()["body"] == "learning API Testing with pytest"
    data = response.json()
    assert "id" in data

def test_put_post(api_client):
    url = f'{BASE_URL}/posts/1'
    payload={"userId": 1,"title":"updated API Automation","body":"updated using put request"}
    response = api_client.put(url,payload)
    assert response.status_code == 200
    assert response.json()["title"] == "updated API Automation"
    assert response.json()["body"] == "updated using put request"
    assert response.json()["userId"]=="1"

def test_delete_post(api_client):
    url = f'{BASE_URL}/posts/1'
    response=api_client.delete(url)
    assert response.status_code == 200
