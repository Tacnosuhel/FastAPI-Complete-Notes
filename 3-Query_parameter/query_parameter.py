from fastapi import FastAPI
app=FastAPI()

@app.get("/iteams") # name is optional or price is a default parameter
def iteam(name:str=None,price:int=0):
  return {
    "Name":name,
    "Price":price
  }
