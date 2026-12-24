""""
Web Crawling kya hai?

Web Crawling ka matlab automatically websites ke pages ko visit karke information discover aur collect karna.

-> Har website web crawling allow nhi krte  

Example: Google websites ke pages crawl karta hai taaki unhe search results mein index kar sake.
Python libraries
Library	       Use
Requests	     Website se HTML fetch
BeautifulSoup	 HTML se data extract
Scrapy	       Large-scale crawling
Selenium	     Browser automation

uv add requests beautifulsoup4
-- Code Start 

import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("h1")

print(title.text)

-- Code End

Crawling vs Scraping
- Crawling: Multiple pages discover aur visit karna.
- Scraping: Page se required data extract karna.

"""