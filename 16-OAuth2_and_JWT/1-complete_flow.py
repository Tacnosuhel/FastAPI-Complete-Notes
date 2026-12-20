from fastapi import FastAPI , Depends , HTTPException
from datetime import datetime , timedelta , timezone
from fastapi.security import OAuth2PasswordBearer , OAuth2PasswordRequestForm
from jose import jwt , JWTError
from passlib.context import CryptContext

app=FastAPI()

# JWT Config
SECRET_KEY="mysecret"
ALGORITHM="HS256"
ACEESS_TOKEN_EXPIRE_MINUTES=30

# Password Hashing setup
pwd_context=CryptContext(schemes=["bcrypt"])

# OauthSetup
oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")

# Dummy User DB
fake_user_db={
  "admin":{
    "username":"admin",
    "hashed_password":pwd_context.hash("1234")
  }
}

# Hash Password
def hash_password(password:str):
  return pwd_context.hash(password)

# verify password
def verify(plain_password,hashed_password):
  return pwd_context.verify(plain_password,hashed_password)


# create token 
def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timezone.utc) + timedelta(minutes=30)
  to_encode.update({
    "exp":expire
  })
  token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

  return token

# login api (oauth2 based)
@app.post("/login")
def login(form_data:OAuth2PasswordRequestForm=Depends()):
  user=fake_user_db.get(form_data.username)
  if not user or not verify(form_data.password,user["hashed_password"]):
    raise HTTPException(
      status_code=400,
      detail="Invalid Username or password"
    )
  aceess_token=create_token({
    "sub":form_data.username
  })

  return {
      "access_token": aceess_token,
      "token_type": "bearer"
  }


# token varify 
def varify_token(token:str=Depends(oauth2_schema)):
  try:
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    username:str=payload.get("sub")
    if username is None:
      raise HTTPException(status_code=401,detail="Invalid or expired token")
    return username
  except JWTError:
    raise HTTPException(status_code=401,detail="Invalid or expired token")


# protected route
@app.get("/secure")
def secure(user:str=Depends(varify_token)):
  return{
    "messages":"Secure Data Accessed",
    "user":user
  }