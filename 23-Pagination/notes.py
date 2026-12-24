""""
Pagination kya hai?
Pagination ka matlab data ko multiple pages mein divide karna.

Example: Website par 100 articles hain, toh ek page par 10 articles show honge.
- Page 1 → Articles 1  - 10
- Page 2 → Articles 11 - 20
- Page 3 → Articles 21 - 30

FastAPI mein pagination
Usually skip aur limit use karte hain.
--code start 
@app.get("/posts")
def get_posts(skip: int = 0, limit: int = 10):

    return posts[skip : skip + limit]

-- code end

API calls:
/posts?skip=0&limit=10
/posts?skip=10&limit=10
/posts?skip=20&limit=10


Meaning
Parameter	Work
skip	Kitne records skip karne hain
limit	Kitne records return karne hain

Remember: Pagination large datasets ko manageable chunks mein fetch karne ke liye use hoti hai.

"""