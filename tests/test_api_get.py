import requests

def test_get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    print("✅ Status Code:", response.status_code)
    print("✅ GET API Test Passed - Total Posts:", len(response.json()))
