from fastapi import FastAPI
from pydantic import BaseModel

class Address(BaseModel):
  city:str
  pincode:int


class User(BaseModel):
  name:str
  age:int
  email:str
  address:Address

app=FastAPI()

@app.post("/user_data")
def user_data(user:User):
  return{
    "messages":"User data created",
    "user_details":user
  }