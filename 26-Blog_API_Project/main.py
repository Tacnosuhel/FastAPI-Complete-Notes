"""
-- API Logic
Isme hum:
- FastAPI endpoints banayenge.
- User se data receive karenge.
- Database se data insert/read/update/delete karenge.
- SQLAlchemy sessions use karenge.
"""

from fastapi import FastAPI , Depends , HTTPException
from sqlalchemy.orm import Session
from database import engine , SessionLocal
import models , schemas

# create table in db if exist then not created
models.Base.metadata.create_all(bind=engine)

app=FastAPI()

# db dependency
def get_db():
  db=SessionLocal()

  try:
    yield db
  finally:
    db.close()

# home Route 
@app.get("/")
def home():
  return {
    "messages":"Blog API Started"
  }

