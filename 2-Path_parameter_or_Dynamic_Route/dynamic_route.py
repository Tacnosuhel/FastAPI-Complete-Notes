from fastapi import FastAPI
app=FastAPI()

@app.get("/users/{user_id}")
def users(user_id:int):
  return {"Users Id":user_id}

