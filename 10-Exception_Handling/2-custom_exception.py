from fastapi import FastAPI,HTTPException

app=FastAPI()

class UserNotFound(Exception):
  def __init__(self, name):
    self.name=name

@app.get("/user/{name}")
def get_users(name:str):
  if name !="Suhel" :
    raise UserNotFound(name)
  return {
    "id":1,
    "name":name
  }

# Error pr ye Server not found de rha hai , pr ye shi nhi hai ab hum Global Exception dekhenge.