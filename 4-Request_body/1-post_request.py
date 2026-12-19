from fastapi import FastAPI
app=FastAPI()

@app.post("/user-data")
def user_data(name:str,salary:int):
  return {
    "User Name":name,
    "User Salary":salary
  }