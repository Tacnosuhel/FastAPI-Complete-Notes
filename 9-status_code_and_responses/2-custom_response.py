from fastapi import FastAPI,status

app=FastAPI()

@app.post("/user_created",status_code=status.HTTP_201_CREATED)
def user_created():
  return {"messgaes":"User Created"}

@app.get("/user")
def custom_response():
  return {"Status":"Success","messgaes":"User Created","user":{
    "name":"Suhel","Age":21
  }}