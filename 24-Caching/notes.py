"""
Caching kya hai?
Caching ka matlab frequently used data ko temporarily store karna, taaki next time database/API se dobara fetch na karna pade.

Example:

Tum news API call karte ho.
- First request → API se data fetch (2 seconds).
- Second request → Cache se data return (0.1 seconds).

FastAPI mein caching
Popular libraries:
- fastapi-cache2
- Redis
Simple example (Python dictionary)
cache = {}

@app.get("/news")
def get_news():

    if "news" in cache:
        return cache["news"]

    data = {"news": ["AI", "ML", "GenAI"]}

    cache["news"] = data

    return data

Benefits
1. Response faster.
2. API calls kam.
3. Database load kam.
Important: Cache mein data permanently nahi hota. Usually expiry time (TTL) set karte hain.

Remember: Caching = Frequently used data ko temporarily store karke faster response dena.

-> time.time() - seconds return karta hai.

-----------------------------------------------------------------------------


TTL = Time To Live

Matlab kisi cached data ki validity kitne time tak rahegi.

Example:

TTL = 60  # seconds

if time.time() - last_fetch > TTL:
    get_fresh_news()
else:
    return cache_data

Agar TTL = 60 seconds hai:

0  - 60 sec → cached data valid.

60 sec ke baad → fresh data fetch.

Short mein: TTL batata hai ki cache data kitni der tak valid rahega.



"""