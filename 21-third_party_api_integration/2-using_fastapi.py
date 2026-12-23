from fastapi import FastAPI , HTTPException
import requests
import os
from dotenv import load_dotenv


load_dotenv()
app=FastAPI()

@app.get("/posts")
def get_data():
  url=os.getenv("URL","")
  response=requests.get(url)

  if response.status_code != 200:
    raise HTTPException(status_code=404,detail="Page Not Found")
  return {
    "Message":"Complete Data is Here",
    "data":response.json()
  }

@app.get("/posts/{post_id}")
def get_single_data(post_id:int):
  url=os.getenv("URL","")
  response=requests.get(f"{url}/{post_id}")
  if response.status_code != 200:
    raise HTTPException(status_code=404,detail="Page Not Found")
  return {
    "Message":"Id Based Data is Here",
    "data":response.json()
  }
