from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app=FastAPI()

@app.get("/news")
def get_news():
  url="https://indianexpress.com/search/"
  response=requests.get(url)
  soup=BeautifulSoup(response.text,"html.parser")
  title=[]

  for iteam in soup.find_all("p"):
    title.append(iteam.text)

  return {
    "news":title
  }
