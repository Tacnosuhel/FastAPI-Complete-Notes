"""
1. Token kya hota hai?
Token ek string hoti hai jo user ki identity/authentication ko represent karti hai.

Example JWT token:
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

Ye normal response nahi hai. jisse server verify karta hai ki user authenticated hai ya nahi.

1. Token aata kahan se hai?
- User Login karta hai (Username + Password).
- Server credentials verify karta hai.
- Valid hone par server JWT token generate karke response mein bhejta hai.
2. Header mein kyun bhejte hain, JSON Body mein kyun nahi?
- Header mein Authorization authentication ke liye standard hai.
- GET request mein normally body nahi hoti.
- Middleware easily header se token verify kar sakta hai.

-------------------------------------------------

Middleware kya hai?
Middleware ek function hota hai jo request aur response ke beech mein execute hota hai.

Iski zarurat kyun hai?
Suppose tumhare paas 10 protected APIs hain.

Agar har API mein token verification ka code likhoge, toh code repeat hoga.

Middleware se common checking ek jagah ho sakti hai.

FastAPI mein zaroori hai kya?
Nahi! Token verification ke liye middleware compulsory nahi hai.

FastAPI mein Depends() se bhi authentication check kar sakte ho.

Middleware vs Depends()
1. Middleware
- Request API endpoint tak pahunchne se pehle execute hota hai.
- Automatically multiple/all requests par apply ho sakta hai.
- Example: Logging, CORS, request timing.
2. Depends()
- Sirf un API endpoints par execute hota hai jahan use lagaya hai.
- Specific functionality provide ya check karta hai.
- Example: Token verification, database connection, authentication.

"""

from fastapi import FastAPI , Header , HTTPException , Depends
app=FastAPI()

def check_token(token:str=Header(None)):
  if token != "Suhel@123":
    raise HTTPException(
      status_code=404,
      detail="Unautherized Token"
    )
  return{
    "messages":"Authentication Verify Sucessfully",
    "Token":token
  }

@app.get("/token")
def get_token(data=Depends(check_token)):
  return data