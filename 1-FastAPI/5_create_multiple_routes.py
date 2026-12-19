from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def home():
  return {"message":"Welcome To FastAPI"}

@app.get("/About")
def about():
  return {"message":"That's About section"}

@app.get("/users")
def users():
  return{
    "users":["Suhel","Allim","Anmol"]
  }