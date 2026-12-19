from fastapi import FastAPI,status,HTTPException

app=FastAPI()

@app.post("/user_created",status_code=status.HTTP_201_CREATED)
def user_created():
  return {"messgaes":"User Created"}

@app.get("/user")
def custom_response():
  return {"Status":"Success","messgaes":"User Created","user":{
    "name":"Suhel","Age":21
  }}

@app.get("/user/{user_id}")
def user_found(user_id:int):
  if user_id !=1:
    raise HTTPException(
      status_code=404,
      detail="Iteam Not Found"
    )
  return {"Status":"Success","messgaes":"User Created","user":{
    "name":"Suhel","Age":21
  }}