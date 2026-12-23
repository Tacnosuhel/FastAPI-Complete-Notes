from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

# home route api checking 
def test_home_api():
  response = client.get("/")
  assert response.status_code == 200
  assert response.json() == {"Message":"API Running..."}

# add route api checking 
def test_add_api():
  response = client.get("/add?a=10&b=-5")
  assert response.status_code == 200
  assert response.json() == {"message":5}