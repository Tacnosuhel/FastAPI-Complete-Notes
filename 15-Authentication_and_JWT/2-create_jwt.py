"""
# Authentication proper flow -----------
1. Token Generate 
2. Token verify 
3. After varify ek secure data ko access krna 

-> Ye humne Build Kiya isme 
"""

from fastapi import FastAPI , Depends , Header , HTTPException
from datetime import datetime , timedelta , timezone
from jose import jwt
app=FastAPI()

SECRET_KEY="mysecret"
ALGORITHM="HS256"

# create token 
def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timezone.utc) + timedelta(minutes=30)
  to_encode.update({
    "exp":expire
  })
  token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

  return token

# login api (token generate)
@app.post("/login")
def login(username:str,password:str):
  if username != "admin" or password !="1234":
    raise HTTPException(status_code=404,detail="Invalid User")

  token = create_token({
    "sub":username
  }) 
  return {
    "access token":token
  }

# token varify 
def varify(token:str=Header(None)):
  try:
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    return payload
  except:
    raise HTTPException(status_code=401,detail="Invalid or expired token")


# protected route
@app.get("/secure")
def secure(user=Depends(varify)):
  return{
    "messages":"Secure Data Accessed",
    "user":user
  }