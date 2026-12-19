from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
users=[]

class Users(BaseModel):
  id:int
  name:str
  age:int

@app.post("/users")
def users_created(user:Users):
  users.append(user)
  return {"Messages":"Data Created","Users":users}

@app.put("/users/{user_id}")
def update(user_id:int,updated_data:Users,notify:bool=False):
  for index , user in enumerate(users):
    if user.id==user_id:
      users[index]=updated_data
      return {"messages":"Updated","notify":notify,"User":users}
  return {"Error":"Not Found"}
