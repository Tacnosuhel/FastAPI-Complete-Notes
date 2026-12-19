from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

# request model , input define krte hai yha pr , client se data bhejna
class Users(BaseModel):
  name:str
  age:int
  password:int

# output structure define krna , client ko data bhejna 
class User_Response(BaseModel):
  name:str
  age:int

@app.get("/users",response_model=User_Response)
def user_created():
  return {
    "name":"Suhel",
    "age":21,
    "password":12345
  }