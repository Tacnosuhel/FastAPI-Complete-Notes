from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse

app=FastAPI()

class UserNotFound(Exception):
  def __init__(self, name):
    self.name=name

@app.exception_handler(UserNotFound)
def user_not_found(request:Request,exp:UserNotFound):
  return JSONResponse(
    status_code=404,
    content={
      "Status":"Error",
      "message":f"User {exp.name} Not Found"
    }
  )
@app.get("/user/{name}")
def get_users(name:str):
  if name !="Suhel" :
    raise UserNotFound(name)
  return {
    "id":1,
    "name":name
  }

