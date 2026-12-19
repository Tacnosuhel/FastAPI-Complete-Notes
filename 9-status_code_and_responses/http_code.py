from fastapi import FastAPI,status

app=FastAPI()

@app.post("/user_created",status_code=status.HTTP_201_CREATED)
def user_created():
  return {"messgaes":"User Created"}