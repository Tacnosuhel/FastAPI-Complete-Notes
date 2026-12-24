from bs4 import BeautifulSoup
import requests

url="https://example.com"

response=requests.get(url)

soup=BeautifulSoup(response.text,"html.parser")

print(soup.title.text if soup.title else "Title not found")