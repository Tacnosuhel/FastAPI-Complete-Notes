"""
------  Validate the Schemas ------

from_attributes=True => SQLAlchemy object se Pydantic data read kar sakta hai.

Future mein kab use karna hai?
Jab bhi:
- SQLAlchemy ORM object ko Pydantic schema mein convert karna ho.
- FastAPI mein ORM object ko response ke roop mein return karna ho.
""" 

from pydantic import BaseModel

# input schema 
class BlogCreate(BaseModel):
  title:str
  content:str

# response/output schema
class BlogResponse(BaseModel):
  id:int
  title:str
  content:str

  class Config:
    from_attributes=True