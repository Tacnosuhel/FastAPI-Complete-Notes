from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
  return {
    "Message":"API Running..."
  }

@app.get("/add")
def add(a:int,b:int):
  return {
    "message":a+b
  }