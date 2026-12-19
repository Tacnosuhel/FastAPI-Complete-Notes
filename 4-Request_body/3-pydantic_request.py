from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class User(BaseModel):
  name:str
  age:int

@app.post("/user_data")
def user_data(user:User):
  return {
    "messages":"User Details",
    "user_details":user
  }
