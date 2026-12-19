from fastapi import FastAPI
app=FastAPI()

@app.post("/user-data")
def user_data(user:dict):
  return {
    "Messages":"User Information",
    "User":user
  }

# But isme Hum data Validation nhi kr pa rhe hai To ab hum "Pydantic" ka use krenge 